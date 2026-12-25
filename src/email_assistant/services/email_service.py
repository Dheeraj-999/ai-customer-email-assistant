
from ..chains.analysis_chain import analyze_email
from ..chains.reply_chain import generate_reply
from ..guidelines import REPLY_GUIDELINES
from ..schemas import EmailResponse


def process_email(
    customer_name: str,
    subject: str,
    body: str
) -> EmailResponse:

    # STEP 1: Analyse the customer email
    analysis_result = analyze_email(
        customer_name=customer_name,
        subject=subject,
        body=body
    )

    # STEP 2: Generate a reply using the analysis
    reply_result = generate_reply(
        customer_name=customer_name,
        subject=subject,
        body=body,
        analysis=analysis_result.model_dump_json(),
        guidelines=REPLY_GUIDELINES
    )

    # STEP 3: Combine both results
    final_response = EmailResponse(
        analysis=analysis_result,
        reply=reply_result
    )

    # STEP 4: Return the complete response
    return final_response
