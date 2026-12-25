
from src.email_assistant.chains.analysis_chain import analyze_email
from src.email_assistant.chains.reply_chain import generate_reply
from src.email_assistant.guidelines import REPLY_GUIDELINES


# Customer email details
customer_name = "Anita"
subject = "Charged twice"
body = "I was charged twice for order 4821. Please refund me."


# STEP 1: Analyse the customer email
print("Running Analysis Chain...")

analysis_result = analyze_email(
    customer_name,
    subject,
    body
)

print("\nAnalysis Result:")
print(analysis_result.model_dump_json(indent=2))


# STEP 2: Generate the reply draft
print("\nRunning Reply Chain...")

reply_result = generate_reply(
    customer_name=customer_name,
    subject=subject,
    body=body,
    analysis=analysis_result.model_dump_json(),
    guidelines=REPLY_GUIDELINES
)


# STEP 3: Display the final reply
print("\nGenerated Reply Draft:")
print(reply_result.model_dump_json(indent=2))
