"""
Stage 3: Single Video with Exception Handling
- Single API key
- Single video ID
- Added try-except for network errors

Learning: If internet disconnects, the code doesn't crash.
It keeps running and retries when internet comes back.
"""

import time
import requests
import locale
from config import API_KEYS, VIDEO_IDS

# Set locale for comma formatting
locale.setlocale(locale.LC_ALL, 'en_US')

# Get API key and video ID from config.py (kept secure, not hardcoded)
API_KEY = API_KEYS[0]
VIDEO_ID = VIDEO_IDS[0]


def get_video_statistics(video_id):
    """
    Fetch video info from YouTube API.
    
    NEW: Added try-except to handle network errors.
    If internet is down, returns None instead of crashing.
    """
    url = f'https://www.googleapis.com/youtube/v3/videos?part=snippet,statistics&id={video_id}&key={API_KEY}'
    
    try:
        # Try to make the API request
        response = requests.get(url, headers={'Accept': 'application/json'})
        
        if response.status_code == 200:
            data = response.json()
            if 'items' in data and data['items']:
                return data['items'][0]
            else:
                print("Failed to retrieve video statistics.")
                return None
        else:
            print("Failed to retrieve video statistics.")
            return None
            
    except requests.exceptions.RequestException:
        # This catches all network errors:
        # - No internet connection
        # - Server not responding
        # - Connection timeout
        print("No internet")
        return None


# ==================== MAIN CODE ====================

# Get initial video info
video_info = get_video_statistics(VIDEO_ID)

if video_info:
    # Extract view count
    initial_view_count = int(video_info['statistics']['viewCount'])
    
    # Extract and format title
    title = video_info['snippet']['title']
    if len(title.split()) > 4:
        formatted_title = ' '.join(title.split()[:4]) + '...'
    else:
        formatted_title = title
    
    # Format view count with commas
    formatted_view_count = locale.format_string("%d", initial_view_count, grouping=True)
    
    # Get current time
    current_time = time.strftime('%Y-%m-%d %H:%M:%S')
    
    # Print initial stats
    print(f"{current_time} | {formatted_title} | Current Views: {formatted_view_count} | Views Gain/Loss: +0")
    
    # Remember this view count
    last_view_count = initial_view_count
else:
    print("Failed to get initial statistics. Check your connection.")
    exit()

# Keep checking views forever
while True:
    video_info = get_video_statistics(VIDEO_ID)
    
    if video_info:
        # Get current view count
        view_count = int(video_info['statistics']['viewCount'])
        
        # Only print if views changed
        if last_view_count is None or view_count != last_view_count:
            if last_view_count is not None:
                # Extract and format title
                title = video_info['snippet']['title']
                if len(title.split()) > 4:
                    formatted_title = ' '.join(title.split()[:4]) + '...'
                else:
                    formatted_title = title
                
                # Calculate gain/loss
                views_gain_loss = view_count - last_view_count
                
                # Format numbers
                formatted_gain_loss = locale.format_string("%+d", views_gain_loss, grouping=True)
                formatted_view_count = locale.format_string("%d", view_count, grouping=True)
                
                # Get current time
                current_time = time.strftime('%Y-%m-%d %H:%M:%S')
                
                # Print update
                print(f"{current_time} | {formatted_title} | Current Views: {formatted_view_count} | Views Gain/Loss: {formatted_gain_loss}")
            
            last_view_count = view_count
    else:
        # When internet is down or API fails, just print "___" and keep running
        # The code will try again after the sleep interval
        print("___")
    
    # Wait 5 minutes (300 seconds) before checking again
    # YouTube typically updates views every 5 minutes
    time.sleep(300)
