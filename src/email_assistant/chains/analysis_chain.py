
from langchain_core.output_parsers import PydanticOutputParser

from ..models.model import llm
from ..models.schemas import EmailAnalysis
from ..prompts.prompts import ANALYSIS_PROMPT
from ..guardrails.validation import invoke_with_retry


# Create Pydantic output parser
parser = PydanticOutputParser(
    pydantic_object=EmailAnalysis
)


# Add schema instructions to the prompt
analysis_prompt = ANALYSIS_PROMPT.partial(
    format_instructions=parser.get_format_instructions()
)


def analyze_email(
    customer_name: str,
    subject: str,
    body: str
) -> EmailAnalysis:
    """
    Analyze a customer email using Gemini.
    """

    result = invoke_with_retry(
        prompt=analysis_prompt,
        llm=llm,
        parser=parser,
        inputs={
            "customer_name": customer_name,
            "subject": subject,
            "body": body,
            "validation_error": "No previous validation error."
        }
    )

    return result
