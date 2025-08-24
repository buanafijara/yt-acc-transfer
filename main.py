from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

flow = InstalledAppFlow.from_client_secrets_file(
    'client_secrets.json',
    scopes=['https://www.googleapis.com/auth/youtube'])

flow.run_local_server()
credentials = flow.credentials

youtube = build('youtube', 'v3', credentials=credentials)
# response = sqladmin.instances().list(project='exemplary-example-123').execute()
resposne = youtube.subscriptions().list(
    mine=True,
   part="Snippet"
).execute()

print(response)

