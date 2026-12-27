
from ..data.sample_emails import SAMPLE_EMAILS
from ..services.email_service import process_email
from ..exceptions.email_exceptions import EmailAssistantException


def main():
    """Run the email assistant from the terminal."""

    print("\n===== AI Customer Email Assistant =====\n")

    # Display available sample emails.
    for index, email in enumerate(SAMPLE_EMAILS, start=1):
        print(f"{index}. {email['subject']}")

    # Ask the user to select an email.
    choice = input("\nSelect an email number: ")

    # Validate the selection.
    if not choice.isdigit():
        print("Invalid input. Please enter a number.")
        return

    index = int(choice) - 1

    if index < 0 or index >= len(SAMPLE_EMAILS):
        print("Invalid email selection.")
        return

    email = SAMPLE_EMAILS[index]

    try:
        # Process the selected email.
        result = process_email(
            customer_name=email["sender_name"],
            subject=email["subject"],
            body=email["body"]
        )

        # Display analysis.
        print("\n===== EMAIL ANALYSIS =====")
        print(result.analysis.model_dump_json(indent=2))

        # Display generated reply.
        print("\n===== REPLY DRAFT =====")
        print(result.reply.model_dump_json(indent=2))

    except EmailAssistantException as error:
        print(f"\nEmail processing failed: {error}")


if __name__ == "__main__":
    main()
