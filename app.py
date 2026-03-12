"""Flask application — AI Customer Feedback Analyzer."""

from flask import Flask, render_template, request, jsonify, redirect, url_for, flash
from sqlalchemy import func
from config import Config
from models import db, Feedback
from preprocessing import preprocess
from llm_engine import analyze_feedback


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    db.init_app(app)

    with app.app_context():
        db.create_all()

    # ── Routes ──────────────────────────────────────────────────────────

    @app.route("/")
    def index():
        """Feedback submission page."""
        return render_template("index.html")

    @app.route("/analyze", methods=["POST"])
    def analyze():
        """Accept feedback, run LLM analysis, store result, show output."""
        raw_text = request.form.get("feedback", "").strip()

        if not raw_text:
            flash("Please enter some feedback text.", "warning")
            return redirect(url_for("index"))

        # Preprocess
        cleaned = preprocess(raw_text)

        # LLM analysis
        result = analyze_feedback(cleaned)

        # Store in DB
        entry = Feedback(
            text=raw_text,
            sentiment=result["sentiment"],
            issue_type=result["issue_type"],
            priority=result["priority"],
            summary=result["summary"],
            recommended_action=result["recommended_action"],
        )
        db.session.add(entry)
        db.session.commit()

        return render_template("index.html", result=entry.to_dict(), raw_text=raw_text)

    @app.route("/dashboard")
    def dashboard():
        """Analytics dashboard page."""
        return render_template("dashboard.html")

    @app.route("/history")
    def history():
        """Feedback history page."""
        entries = Feedback.query.order_by(Feedback.created_at.desc()).all()
        return render_template("history.html", entries=[e.to_dict() for e in entries])

    @app.route("/api/analytics")
    def api_analytics():
        """JSON endpoint for Chart.js data."""
        total = Feedback.query.count()

        # Sentiment counts
        sentiment_counts = dict(
            db.session.query(Feedback.sentiment, func.count(Feedback.id))
            .group_by(Feedback.sentiment)
            .all()
        )

        # Issue type counts
        issue_counts = dict(
            db.session.query(Feedback.issue_type, func.count(Feedback.id))
            .group_by(Feedback.issue_type)
            .all()
        )

        # Priority counts
        priority_counts = dict(
            db.session.query(Feedback.priority, func.count(Feedback.id))
            .group_by(Feedback.priority)
            .all()
        )

        # Top complaint category (exclude Praise)
        top_category = (
            db.session.query(Feedback.issue_type, func.count(Feedback.id).label("cnt"))
            .filter(Feedback.issue_type != "Praise")
            .group_by(Feedback.issue_type)
            .order_by(func.count(Feedback.id).desc())
            .first()
        )

        negative_count = sentiment_counts.get("Negative", 0)
        negative_pct = round((negative_count / total) * 100, 1) if total > 0 else 0

        return jsonify(
            {
                "total": total,
                "negative_pct": negative_pct,
                "top_category": top_category[0] if top_category else "N/A",
                "sentiment": sentiment_counts,
                "issues": issue_counts,
                "priorities": priority_counts,
            }
        )

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(host="0.0.0.0", port=8000, debug=True)
