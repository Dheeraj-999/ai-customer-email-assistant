
from typing import Literal

from pydantic import BaseModel, Field, ConfigDict


# 1. Validate incoming customer email
class EmailRequest(BaseModel):
    customer_name: str = Field(min_length=1, max_length=100)
    subject: str = Field(min_length=1, max_length=200)
    body: str = Field(min_length=1, max_length=10000)


# 2. Structure of the LLM email analysis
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

    summary: str = Field(min_length=1)

    key_details: list[str]


# 3. Structure of the generated reply
class ReplyDraft(BaseModel):
    subject: str = Field(min_length=1)
    body: str = Field(min_length=1)
    needs_human_review: bool


# 4. Complete application response
class EmailResponse(BaseModel):
    analysis: EmailAnalysis
    reply: ReplyDraft
