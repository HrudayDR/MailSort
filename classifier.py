
def classify_email(subject, body):
    text = (subject + " " + body).lower()

    categories = {
        "Work": ["meeting", "project", "deadline", "office", "report"],
        "Personal": ["family", "friend", "birthday", "dinner", "hello"],
        "Promotions": ["discount", "offer", "sale", "coupon", "deal"],
        "Spam": ["lottery", "winner", "claim prize", "free money", "urgent payment"]
    }

    for category, keywords in categories.items():
        for keyword in keywords:
            if keyword in text:
                return category

    return "General"


def detect_priority(subject, body):
    text = (subject + " " + body).lower()

    urgent_keywords = ["urgent", "immediately", "asap", "important", "deadline"]

    for keyword in urgent_keywords:
        if keyword in text:
            return "High"

    return "Normal"
