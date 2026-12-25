from typing import Literal

from pydantic import BaseModel, Field


class EmailAnalysis(BaseModel):
    category: Literal[
        "billing",
        "technical",
        "refund",
        "feature_request",
        "general"
    ]

    sentiment: Literal["positive", "neutral", "negative"]

    urgency: Literal["low", "medium", "high"]

    summary: str = Field(description="One-sentence summary of the email")

    key_details: list[str] = Field(
        description="Important details extracted from the email"
    )


class ReplyDraft(BaseModel):
    subject: str

    body: str

    needs_human_review: bool


class EmailResponse(BaseModel):
    analysis: EmailAnalysis
    reply: ReplyDraft