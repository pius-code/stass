import os.path
from google.oauth2.credentials import Credentials
from google.auth.transport.requests import Request
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

SCOPES = [
    # Read access
    "https://www.googleapis.com/auth/classroom.courses.readonly",  # noqa  # List courses
    "https://www.googleapis.com/auth/classroom.courseworkmaterials.readonly",  # noqa  # View lecture slides
    "https://www.googleapis.com/auth/classroom.announcements.readonly",  # noqa # Read announcements
    # Write access for submissions
    "https://www.googleapis.com/auth/classroom.coursework.me",
    "https://www.googleapis.com/auth/classroom.student-submissions.me.readonly",  # noqa
]


async def connect_to_classroom():
    """connect to google classroom and return the service object"""
    creds = None
    if os.path.exists("token.json"):
        creds = Credentials.from_authorized_user_file("token.json", SCOPES)
        # Check if stored scopes match current scopes
        if creds and creds.scopes and set(creds.scopes) != set(SCOPES):
            os.remove("token.json")
            creds = None
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                "credentials.json", SCOPES
            )  # noqa
            creds = flow.run_local_server(port=0)
        with open("token.json", "w") as token:
            token.write(creds.to_json())
    try:
        service = build("classroom", "v1", credentials=creds)
        return service
    except HttpError as e:
        print(f"An error has happened, bro check it out: {e}")
        raise
