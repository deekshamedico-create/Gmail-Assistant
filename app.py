from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

SCOPES = [
    "https://www.googleapis.com/auth/gmail.readonly"
]

flow = InstalledAppFlow.from_client_secrets_file(
    "credentials.json",
    SCOPES
)

creds = flow.run_local_server(port=0)

service = build(
    "gmail",
    "v1",
    credentials=creds
)

results = service.users().messages().list(
    userId='me',
    labelIds=['UNREAD'],
    maxResults=10
).execute()

messages = results.get('messages', [])

print("\nUnread Emails:\n")

for msg in messages:

    message = service.users().messages().get(
        userId='me',
        id=msg['id']
    ).execute()

    headers = message['payload']['headers']

    subject = next(
        (h['value'] for h in headers if h['name'] == 'Subject'),
        "No Subject"
    )

    print(subject)
