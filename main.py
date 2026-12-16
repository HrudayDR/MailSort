
from databse import create_database, add_email, get_emails
from classifier import classify_email, detect_priority

create_database()

sample_emails = [
    (
        "manager@company.com",
        "Project Meeting",
        "We have an important project deadline"
    ),
    (
        "friend@gmail.com",
        "Birthday Dinner",
        "Hello! Join us for dinner tonight"
    ),
    (
        "offers@shop.com",
        "Special Discount",
        "Get an amazing sale offer today"
    ),
    (
        "unknown@gmail.com",
        "Lottery Winner",
        "Claim your free money prize"
    )
]

for sender, subject, body in sample_emails:
    category = classify_email(subject, body)
    priority = detect_priority(subject, body)

    add_email(sender, subject, body, category, priority)

print("\nMAILSORT CLASSIFICATION RESULTS\n")

for email in get_emails():
    print(email)
