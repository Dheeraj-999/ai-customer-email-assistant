#to test the email service, (Previously, we called both chains separately in test_reply.py)
from src.email_assistant.services.email_service import process_email


# Customer email
result = process_email(
    customer_name="Anita",
    subject="Charged twice",
    body="I was charged twice for order 4821. Please refund me."
)


# Display the complete response
print("\nFinal Email Response:")
print(result.model_dump_json(indent=2))
