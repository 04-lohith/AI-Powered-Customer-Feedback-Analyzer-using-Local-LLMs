"""Text preprocessing utilities for customer feedback."""

import re


def preprocess(text: str) -> str:
    """Clean and normalise customer feedback text.

    Steps:
        1. Convert to lowercase
        2. Remove special characters (keep alphanumeric + basic punctuation)
        3. Collapse multiple spaces
        4. Strip leading/trailing whitespace
    """
    text = text.lower()
    # Keep letters, digits, spaces, and basic punctuation
    text = re.sub(r"[^a-z0-9\s.,!?'\"-]", " ", text)
    # Collapse whitespace
    text = re.sub(r"\s+", " ", text)
    return text.strip()
