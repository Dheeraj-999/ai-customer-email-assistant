
from ..exceptions.email_exceptions import InvalidEmailInputError


# Maximum estimated tokens allowed in a customer email.
MAX_EMAIL_TOKENS = 4000


def estimate_tokens(text: str) -> int:
    """
    Estimate token count using approximately 4 characters per token.

    This is an approximation, not an exact Gemini tokenizer count.
    """
    return max(1, len(text) // 4)


def validate_token_limit(
    customer_name: str,
    subject: str,
    body: str,
    max_tokens: int = MAX_EMAIL_TOKENS
) -> None:
    """
    Check whether the customer email exceeds the token limit.
    """

    # Combine the email fields for estimation.
    email_text = f"{customer_name}\n{subject}\n{body}"

    # Estimate the number of tokens.
    token_count = estimate_tokens(email_text)

    # Reject emails that exceed the configured limit.
    if token_count > max_tokens:
        raise InvalidEmailInputError(
            f"Email is too large. Estimated tokens: {token_count}. "
            f"Maximum allowed: {max_tokens}."
        )
