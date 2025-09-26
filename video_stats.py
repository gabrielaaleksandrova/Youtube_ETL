import requests
import json

API_KEY="AIzaSyBuZoAXcd7BERyuKerhx9YWlWFgNbqMiD0"
CHANNEL_HANDLE="MrBeast"

def get_playlist_id():

    try:

        url= f"https://youtube.googleapis.com/youtube/v3/channels?part=contentDetails&forHandle={CHANNEL_HANDLE}&key={API_KEY}"

        response = requests.get(url, verify=False)


        response.raise_for_status()

        #print(response)

        data=response.json()

        #print(json.dumps(data,indent=4))

        #getting the channel playlist id
        channel_playlist_id=data['items'][0]['contentDetails']['relatedPlaylists']['uploads']

        print(channel_playlist_id)
        return channel_playlist_id
    
    except requests.exceptions.RequestException as e:
        raise e
    
#if the script is run directly from vs code (not imported library),then this will be executed
if __name__=="__main__":
    print("playlist id will be executed")
    get_playlist_id()
else:
    print("function will not be executed")


