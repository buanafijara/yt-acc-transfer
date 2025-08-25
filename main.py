from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

def get_subscriptions(ytb_build:build, nextPageToken:str=None, maxResults:int=5):
    subscriptions = ytb_build.subscriptions().list(
        mine=True,
        part='snippet',
        maxResults=maxResults,
        pageToken=nextPageToken
    ).execute()
    if subscriptions.get("nextPageToken", None):
        return [subscriptions] + get_subscriptions(ytb_build, subscriptions.get("nextPageToken"), maxResults)
    
    return [subscriptions]

def transfer_subscription():

    flow_source = InstalledAppFlow.from_client_secrets_file(
        'client_secrets_source.json',
        scopes=['https://www.googleapis.com/auth/youtube'])

    flow_source.run_local_server()
    credentials_source = flow_source.credentials

    youtube_source = build('youtube', 'v3', credentials=credentials_source)

    subs_source = get_subscriptions(youtube_source)
    channels_source = []
    for sub in subs_source:
        channels_source += sub["items"]


    flow_target = InstalledAppFlow.from_client_secrets_file(
        'client_secrets_target.json',
        scopes=['https://www.googleapis.com/auth/youtube'])

    flow_target.run_local_server()
    credentials_target = flow_target.credentials

    youtube_target = build('youtube', 'v3', credentials=credentials_target)

    subs_target = get_subscriptions(youtube_target)
    already_subscribed_titles = []
    for sub in subs_target:
        for item in sub["items"]:
            already_subscribed_titles.append(item['snippet']['title'])
    for channel_source in channels_source:
        if channel_source['snippet']['title'] in already_subscribed_titles:
            # Avoid already subscribed channel
            continue
        try:
            response = youtube_target.subscriptions().insert(part='snippet', body={
                "snippet": {
                    "resourceId": channel_source["snippet"]["resourceId"]
                }
            }).execute()
            print(f"Succesfully subscribing to {channel_source['snippet']['title']}")
        except HttpError as e:
            if e._get_reason() == "The subscription that you are trying to create already exists.":
                print(f"Already subscribed to {channel_source['snippet']['title']}")
                pass
            else:
                raise e
            
def transfer_playlist():
    pass

if __name__ == "__main__":
    # transfer_subscription()
    transfer_playlist()