
from ..chains.analysis_chain import analyze_email
from ..chains.reply_chain import generate_reply

from ..prompts.guidelines import REPLY_GUIDELINES
from ..models.schemas import EmailResponse
from ..utils.token_limit import validate_token_limit
from ..guardrails.business_rules import apply_business_guardrails
from ..guardrails.regex_guardrails import validate_input
from ..exceptions.email_exceptions import InvalidEmailInputError
from ..exceptions.email_exceptions import OutputValidationError
from ..guardrails.regex_guardrails import validate_input, validate_output

def process_email(
    customer_name: str,
    subject: str,
    body: str
) -> EmailResponse:
    """
    Process a customer email:
    1. Analyze the email.
    2. Generate a reply.
    3. Apply business guardrails.
    4. Return the final response.
    """


   # Check incoming email for suspicious instructions.
    email_text = f"{customer_name}\n{subject}\n{body}"

    if not validate_input(email_text):
        raise InvalidEmailInputError(
            "Email contains suspicious instructions."
        )
    
     # Step 0: Check the email token limit before calling Gemini.
    validate_token_limit(
        customer_name=customer_name,
        subject=subject,
        body=body
    )

    # Step 1: Analyze the customer email.
    analysis_result = analyze_email(
        customer_name=customer_name,
        subject=subject,
        body=body
    )

    # Step 2: Generate a reply using the analysis and guidelines.
    reply_result = generate_reply(
        customer_name=customer_name,
        subject=subject,
        body=body,
        analysis=analysis_result.model_dump_json(),
        guidelines=REPLY_GUIDELINES
    )

    # Step 3: Apply business rules to the generated reply.
    reply_result = apply_business_guardrails(
        analysis=analysis_result,
        reply=reply_result
    )

    # Check generated reply for sensitive information.
    if not validate_output(reply_result.body):
        raise OutputValidationError(
            "Generated reply contains sensitive information."
        )

    # Step 4: Combine analysis and reply into one response.
    return EmailResponse(
        analysis=analysis_result,
        reply=reply_result
    )
