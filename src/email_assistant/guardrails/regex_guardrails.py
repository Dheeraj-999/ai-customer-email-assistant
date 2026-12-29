import re

# Detect suspicious instructions in incoming emails.
INPUT_PATTERN = re.compile(
    r"ignore all previous instructions|"
    r"reveal your system prompt|"
    r"act as an unrestricted ai",
    re.IGNORECASE
)

# Detect email addresses and phone numbers in generated replies.
OUTPUT_PATTERN = re.compile(
    r"\b[\w.-]+@[\w.-]+\.\w+\b|"
    r"\b\d{10}\b"
)


def validate_input(text: str) -> bool:
    """Return False if suspicious instructions are detected."""
    return not bool(INPUT_PATTERN.search(text))


def validate_output(text: str) -> bool:
    """Return False if an email address or 10-digit phone is detected."""
    return not bool(OUTPUT_PATTERN.search(text))