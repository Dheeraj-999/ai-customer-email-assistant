
from src.email_assistant.sample_emails import SAMPLE_EMAILS
from src.email_assistant.services.email_service import process_email


def get_custom_email():
    """Accept a custom email from the user."""

    print("\nEnter customer email details:")

    customer_name = input("Customer name: ").strip()
    subject = input("Email subject: ").strip()
    body = input("Email body: ").strip()

    if not customer_name or not subject or not body:
        print("Error: All fields are required.")
        return None

    return customer_name, subject, body


def display_result(result):
    """Display the analysis and reply draft."""

    print("\n========== EMAIL ANALYSIS ==========")
    print(result.analysis.model_dump_json(indent=2))

    print("\n========== REPLY DRAFT =============")
    print(result.reply.model_dump_json(indent=2))


def main():
    """Main CLI application."""

    print("\nWelcome to AI Customer Email Assistant!")

    while True:
        print("\n1. Select sample email")
        print("2. Enter custom email")
        print("3. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            print("\nAvailable Sample Emails:")

            for index, email in enumerate(SAMPLE_EMAILS, start=1):
                print(f"{index}. {email['subject']}")

            try:
                selection = int(input("\nSelect email number: "))

                if selection < 1 or selection > len(SAMPLE_EMAILS):
                    print("Invalid selection.")
                    continue

                email = SAMPLE_EMAILS[selection - 1]

                customer_name = email["sender_name"]
                subject = email["subject"]
                body = email["body"]

            except ValueError:
                print("Please enter a valid number.")
                continue

        elif choice == "2":
            email_details = get_custom_email()

            if email_details is None:
                continue

            customer_name, subject, body = email_details

        elif choice == "3":
            print("Thank you for using the assistant!")
            break

        else:
            print("Invalid choice. Try again.")
            continue

        try:
            print("\nProcessing customer email...")

            result = process_email(
                customer_name=customer_name,
                subject=subject,
                body=body
            )

            display_result(result)

        except Exception as error:
            print(f"\nUnable to process email: {error}")


if __name__ == "__main__":
    main()
