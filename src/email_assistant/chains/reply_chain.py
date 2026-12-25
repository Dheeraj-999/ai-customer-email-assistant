
from langchain_core.output_parsers import PydanticOutputParser

from ..model import llm
from ..prompts import REPLY_PROMPT
from ..schemas import ReplyDraft
from ..validation import invoke_with_retry


# Create Pydantic parser
parser = PydanticOutputParser(pydantic_object=ReplyDraft)


# Add output format instructions
reply_prompt = REPLY_PROMPT.partial(
    format_instructions=parser.get_format_instructions()
)


# Generate customer reply
def generate_reply(
    customer_name: str,
    subject: str,
    body: str,
    analysis: str,
    guidelines: str
):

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
