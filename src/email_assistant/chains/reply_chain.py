
from langchain_core.output_parsers import PydanticOutputParser

from ..models.model import llm
from ..models.schemas import ReplyDraft
from ..prompts.prompts import REPLY_PROMPT
from ..guardrails.validation import invoke_with_retry


# Parser validates Gemini's response against the ReplyDraft schema.
parser = PydanticOutputParser(pydantic_object=ReplyDraft)

# Add formatting instructions to the prompt.
reply_prompt = REPLY_PROMPT.partial(
    format_instructions=parser.get_format_instructions()
)


def generate_reply(
    customer_name: str,
    subject: str,
    body: str,
    analysis: str,
    guidelines: str
) -> ReplyDraft:
    """Generate a customer support email reply."""

    result = invoke_with_retry(
        prompt=reply_prompt,
        llm=llm,
        parser=parser,
        inputs={
            "customer_name": customer_name,
            "subject": subject,
            "body": body,
            "analysis": analysis,
            "guidelines": guidelines,
            "validation_error": "No previous validation error."
        }
    )

    return result
