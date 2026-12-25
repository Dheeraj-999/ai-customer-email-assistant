
from langchain_core.output_parsers import PydanticOutputParser

from ..model import llm
from ..prompts import ANALYSIS_PROMPT
from ..schemas import EmailAnalysis
from ..validation import invoke_with_retry


# Create Pydantic parser
parser = PydanticOutputParser(pydantic_object=EmailAnalysis)


# Add output format instructions
analysis_prompt = ANALYSIS_PROMPT.partial(
    format_instructions=parser.get_format_instructions()
)


# Analyze customer email
def analyze_email(customer_name: str, subject: str, body: str):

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
