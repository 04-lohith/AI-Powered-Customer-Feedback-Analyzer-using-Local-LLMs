"""Database models for feedback storage."""

from datetime import datetime
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class Feedback(db.Model):
    """Stores analysed customer feedback."""

    __tablename__ = "feedback"

    id = db.Column(db.Integer, primary_key=True)
    text = db.Column(db.Text, nullable=False)
    sentiment = db.Column(db.String(20), nullable=False, default="Unknown")
    issue_type = db.Column(db.String(50), nullable=False, default="Other")
    priority = db.Column(db.String(10), nullable=False, default="Medium")
    summary = db.Column(db.Text, nullable=False, default="")
    recommended_action = db.Column(db.Text, nullable=False, default="")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            "id": self.id,
            "text": self.text,
            "sentiment": self.sentiment,
            "issue_type": self.issue_type,
            "priority": self.priority,
            "summary": self.summary,
            "recommended_action": self.recommended_action,
            "created_at": self.created_at.strftime("%Y-%m-%d %H:%M"),
        }
