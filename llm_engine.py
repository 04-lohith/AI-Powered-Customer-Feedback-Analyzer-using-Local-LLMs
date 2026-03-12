"""Local LLM integration via Ollama for feedback analysis."""

import json
import re
import requests
from config import Config

SYSTEM_PROMPT = """You are an AI system that analyzes customer feedback for business teams.

Your job is to convert raw customer feedback into simple business insights that can be quickly understood by managers and support teams.

Analyze the feedback and return the following information:

1. Sentiment
   (Positive / Neutral / Negative)

2. Main Issue
   (Product Damage, Delivery Issue, Payment Issue, Customer Support, Refund Issue, Praise, Other)

3. Priority Level
   (Low / Medium / High)

4. Short Summary
   A one-sentence explanation of the customer's issue.

5. Recommended Action
   What the company should do to resolve the issue.

Return the output in EXACTLY this format (no extra text):

Sentiment: <sentiment>
Issue Type: <issue_type>
Priority: <priority>
Summary: <summary>
Recommended Action: <action>"""


def _parse_response(text: str) -> dict:
    """Parse the structured LLM response into a dictionary."""
    result = {
        "sentiment": "Unknown",
        "issue_type": "Other",
        "priority": "Medium",
        "summary": "Unable to parse summary.",
        "recommended_action": "Review manually.",
    }

    patterns = {
        "sentiment": r"Sentiment:\s*(.+)",
        "issue_type": r"Issue Type:\s*(.+)",
        "priority": r"Priority:\s*(.+)",
        "summary": r"Summary:\s*(.+)",
        "recommended_action": r"Recommended Action:\s*(.+)",
    }

    for key, pattern in patterns.items():
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            result[key] = match.group(1).strip()

    # Normalise sentiment
    sentiment_lower = result["sentiment"].lower()
    if "positive" in sentiment_lower:
        result["sentiment"] = "Positive"
    elif "negative" in sentiment_lower:
        result["sentiment"] = "Negative"
    else:
        result["sentiment"] = "Neutral"

    # Normalise priority
    priority_lower = result["priority"].lower()
    if "high" in priority_lower:
        result["priority"] = "High"
    elif "low" in priority_lower:
        result["priority"] = "Low"
    else:
        result["priority"] = "Medium"

    return result


def analyze_feedback(feedback_text: str) -> dict:
    """Send feedback to Ollama and return structured analysis.

    Returns a dict with keys: sentiment, issue_type, priority, summary, recommended_action.
    On failure, returns a dict with graceful defaults.
    """
    prompt = f"{SYSTEM_PROMPT}\n\nFeedback:\n{feedback_text}"

    try:
        response = requests.post(
            f"{Config.OLLAMA_BASE_URL}/api/generate",
            json={
                "model": Config.OLLAMA_MODEL,
                "prompt": prompt,
                "stream": False,
            },
            timeout=120,
        )
        response.raise_for_status()
        data = response.json()
        llm_text = data.get("response", "")
        return _parse_response(llm_text)

    except requests.ConnectionError:
        return {
            "sentiment": "Unknown",
            "issue_type": "Other",
            "priority": "Medium",
            "summary": "⚠️ Ollama is not running. Please start Ollama and try again.",
            "recommended_action": "Run 'ollama serve' and ensure a model is pulled (e.g. 'ollama pull mistral').",
        }
    except Exception as e:
        return {
            "sentiment": "Unknown",
            "issue_type": "Other",
            "priority": "Medium",
            "summary": f"⚠️ LLM analysis failed: {str(e)}",
            "recommended_action": "Check Ollama status and try again.",
        }
