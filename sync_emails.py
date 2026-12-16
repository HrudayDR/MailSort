
from gmail_reader import connect_gmail, get_latest_emails
from classifier import classify_email, detect_priority
from databse import add_email, create_database


def sync_emails():
    create_database()

    service = connect_gmail()
    emails = get_latest_emails(service, max_results=10)

    new_count = 0
    duplicate_count = 0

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
            new_count += 1
            print("\nNew email stored!")
        else:
            duplicate_count += 1
            print("\nDuplicate skipped!")

        print("Sender:", sender)
        print("Subject:", subject)
        print("Category:", category)
        print("Priority:", priority)

    print("\n========== SYNC SUMMARY ==========")
    print("New emails:", new_count)
    print("Duplicates skipped:", duplicate_count)


if __name__ == "__main__":
    sync_emails()
