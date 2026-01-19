"""
GreenLaw Input Validators
==========================
Security layer for input validation and filtering.

Prevents:
- Empty or too-short descriptions
- Abusive or threatening content
- Spam URLs
- Injection attempts
"""

import re

# Banned terms that indicate misuse or inappropriate content
BANNED_TERMS = [
    "kill", "attack", "bomb", "threat", "violence",
    "murder", "assault", "weapon", "terrorist", "revenge"
]

# Minimum required length for meaningful description
MIN_DESCRIPTION_LENGTH = 30

# Maximum length to prevent abuse
MAX_DESCRIPTION_LENGTH = 5000


def validate_description(text: str) -> tuple[bool, str]:
    """
    Validate incident description for safety and quality.
    
    Args:
        text: The incident description to validate
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    # Check for empty input
    if not text:
        return False, "Description cannot be empty."
    
    cleaned_text = text.strip()
    
    # Check minimum length
    if len(cleaned_text) < MIN_DESCRIPTION_LENGTH:
        return False, f"Description too short. Minimum {MIN_DESCRIPTION_LENGTH} characters required."
    
    # Check maximum length
    if len(cleaned_text) > MAX_DESCRIPTION_LENGTH:
        return False, f"Description too long. Maximum {MAX_DESCRIPTION_LENGTH} characters allowed."
    
    text_lower = cleaned_text.lower()
    
    # Check for banned terms
    for term in BANNED_TERMS:
        if term in text_lower:
            return False, "Description contains inappropriate content."
    
    # Prevent URLs / spam
    if re.search(r"http[s]?://", text_lower):
        return False, "URLs are not allowed in descriptions."
    
    # Prevent potential script injection
    if re.search(r"<script|javascript:|onclick|onerror", text_lower):
        return False, "Invalid characters detected."
    
    # Prevent SQL-like patterns
    if re.search(r"(drop\s+table|delete\s+from|insert\s+into|update\s+.*set)", text_lower):
        return False, "Invalid input pattern detected."
    
    return True, ""


def sanitize_output(text: str) -> str:
    """
    Sanitize text for safe display.
    Removes potential XSS vectors and normalizes whitespace.
    """
    if not text:
        return ""
    
    # Remove HTML tags
    sanitized = re.sub(r'<[^>]+>', '', text)
    
    # Normalize whitespace
    sanitized = ' '.join(sanitized.split())
    
    return sanitized
