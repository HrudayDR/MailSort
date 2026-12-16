
from classifier import classify_email, detect_priority


def test_work_email():
    assert classify_email(
        "Project meeting",
        "We have a project deadline tomorrow"
    ) == "Work"


def test_personal_email():
    assert classify_email(
        "Birthday dinner",
        "Hello friend, see you tonight"
    ) == "Personal"


def test_promotion_email():
    assert classify_email(
        "Special discount",
        "Get 50 percent off"
    ) == "Promotions"


def test_spam_email():
    assert classify_email(
        "You are a winner",
        "Claim your lottery prize"
    ) == "Spam"


def test_priority():
    assert detect_priority(
        "Urgent meeting",
        "Please attend immediately"
    ) == "High"


def test_normal_priority():
    assert detect_priority(
        "Hello",
        "How are you doing?"
    ) == "Normal"
