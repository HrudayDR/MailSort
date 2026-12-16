
from flask import Flask, render_template, jsonify
from databse import create_database, get_emails

app = Flask(__name__)

create_database()


@app.route("/")
def home():
    emails = get_emails()
    return render_template("index.html", emails=emails)


@app.route("/api/emails")
def api_emails():
    emails = get_emails()

    email_data = []

    for email in emails:
        email_data.append({
            "id": email[0],
            "sender": email[1],
            "subject": email[2],
            "category": email[4],
            "priority": email[5]
        })

    return jsonify(email_data)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
