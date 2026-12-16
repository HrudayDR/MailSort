
import time

from gmail_reader import connect_gmail, get_latest_emails
from classifier import classify_email, detect_priority
from databse import create_database, add_email


CHECK_INTERVAL = 15


def monitor_emails():
    create_database()

    print("Connecting to Gmail...")

    service = connect_gmail()

    print("MailSort live monitoring started!")
    print("Checking for new emails every 15 seconds...")

    while True:
        try:
            emails = get_latest_emails(service, max_results=10)

            for email in emails:
                sender = email["sender"]
                subject = email["subject"]
                body = email["body"]
                gmail_id = email["id"]

                category = classify_email(subject, body)
                priority = detect_priority(subject, body)

                inserted = add_email(
                    sender,
                    subject,
                    body,
                    category,
                    priority,
                    gmail_id
                )

                if inserted:
                    print("\nNEW EMAIL DETECTED!")
                    print("Sender:", sender)
                    print("Subject:", subject)
                    print("Category:", category)
                    print("Priority:", priority)

            time.sleep(CHECK_INTERVAL)

        except Exception as error:
            print("Monitoring error:", error)
            time.sleep(CHECK_INTERVAL)


if __name__ == "__main__":
    monitor_emails()
