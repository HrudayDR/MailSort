
import os
import base64

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build


SCOPES = ["https://www.googleapis.com/auth/gmail.readonly"]


def connect_gmail():
    creds = None

    # Load existing Gmail authentication token
    if os.path.exists("token.json"):
        creds = Credentials.from_authorized_user_file(
            "token.json",
            SCOPES
        )

    # Refresh expired token if possible
    if creds and creds.expired and creds.refresh_token:
        creds.refresh(Request())

        # Save refreshed token
        with open("token.json", "w") as token:
            token.write(creds.to_json())

        print("Gmail authentication token refreshed.")

    # Authenticate if token is missing or invalid
    if not creds or not creds.valid:

        # Docker containers should not launch a browser
        if os.getenv("DOCKER_MODE") == "true":
            raise RuntimeError(
                "Gmail authentication failed inside Docker. "
                "Please authenticate locally and provide a valid token.json."
            )

        print("Starting Gmail authentication...")

        flow = InstalledAppFlow.from_client_secrets_file(
            "credentials.json",
            SCOPES
        )

        creds = flow.run_local_server(port=0)

        # Save authentication token
        with open("token.json", "w") as token:
            token.write(creds.to_json())

        print("Gmail authentication successful!")

    # Connect to Gmail API
    service = build(
        "gmail",
        "v1",
        credentials=creds
    )

    return service


def extract_body(payload):
    body = ""

    if "parts" in payload:
        for part in payload["parts"]:
            body += extract_body(part)

    elif payload.get("mimeType") == "text/plain":
        data = payload.get("body", {}).get("data")

        if data:
            decoded = base64.urlsafe_b64decode(data)
            body += decoded.decode(
                "utf-8",
                errors="replace"
            )

    elif payload.get("mimeType") == "text/html":
        data = payload.get("body", {}).get("data")

        if data and not body:
            decoded = base64.urlsafe_b64decode(data)
            body += decoded.decode(
                "utf-8",
                errors="replace"
            )

    return body


def get_latest_emails(service, max_results=10):

    results = service.users().messages().list(
        userId="me",
        maxResults=max_results
    ).execute()

    messages = results.get("messages", [])
    email_list = []

    for message in messages:

        msg = service.users().messages().get(
            userId="me",
            id=message["id"],
            format="full"
        ).execute()

        headers = msg["payload"].get("headers", [])

        sender = ""
        subject = ""

        for header in headers:

            name = header["name"].lower()

            if name == "from":
                sender = header["value"]

            elif name == "subject":
                subject = header["value"]

        body = extract_body(msg["payload"])

        email_list.append({
            "id": message["id"],
            "sender": sender,
            "subject": subject,
            "body": body
        })

    return email_list


if __name__ == "__main__":

    service = connect_gmail()

    emails = get_latest_emails(service)

    print("\n========== MAILSORT GMAIL INBOX ==========\n")

    for email in emails:

        print("Sender:", email["sender"])
        print("Subject:", email["subject"])
        print("Body:", email["body"][:200])

        print("-" * 45)
