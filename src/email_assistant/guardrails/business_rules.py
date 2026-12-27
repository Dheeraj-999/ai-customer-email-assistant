
from ..models.schemas import EmailAnalysis, ReplyDraft


def apply_business_guardrails(
    analysis: EmailAnalysis,
    reply: ReplyDraft
) -> ReplyDraft:
    """
    Apply company business rules to the generated reply.
    """

    # Billing and refund-related emails require human review
    sensitive_categories = ["billing", "refund"]

    if analysis.category in sensitive_categories:

        #creates a copy of the model with selected fields updated.
        reply = reply.model_copy(
            update={"needs_human_review": True}
        )

    return reply
