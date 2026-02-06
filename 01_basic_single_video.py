"""
Stage 1: Basic YouTube Views Tracker
- Single API key
- Single video ID
- No exception handling (basic version)

This is my first script - just fetch views and print them.
"""

import time
import requests
import locale
from config import API_KEYS, VIDEO_IDS

# Set locale for comma formatting (e.g., 1,000,000 instead of 1000000)
locale.setlocale(locale.LC_ALL, 'en_US')

# Get API key and video ID from config.py (kept secure, not hardcoded)
API_KEY = API_KEYS[0]
VIDEO_ID = VIDEO_IDS[0]


def get_video_statistics(video_id):
    """
    Fetch video info from YouTube API.
    Returns the video data (title, views, etc.) or None if failed.
    """
    # Build the API URL - we need 'snippet' for title and 'statistics' for view count
    url = f'https://www.googleapis.com/youtube/v3/videos?part=snippet,statistics&id={video_id}&key={API_KEY}'
    
    # Make the API request
    response = requests.get(url, headers={'Accept': 'application/json'})
    
    # Check if request was successful (status code 200 means OK)
    if response.status_code == 200:
        data = response.json()
        # Check if we got video data back
        if 'items' in data and data['items']:
            return data['items'][0]
    return None


# ==================== MAIN CODE ====================

# Get initial video info when script starts
video_info = get_video_statistics(VIDEO_ID)

if video_info:
    # Extract view count from the response
    initial_view_count = int(video_info['statistics']['viewCount'])
    
    # Extract and format the title (first 4 words only)
    title = video_info['snippet']['title']
    if len(title.split()) > 4:
        formatted_title = ' '.join(title.split()[:4]) + '...'
    else:
        formatted_title = title
    
    # Format view count with commas
    formatted_view_count = locale.format_string("%d", initial_view_count, grouping=True)
    
    # Get current time
    current_time = time.strftime('%Y-%m-%d %H:%M:%S')
    
    # Print initial stats (Views Gain/Loss is +0 because this is first check)
    print(f"{current_time} | {formatted_title} | Current Views: {formatted_view_count} | Views Gain/Loss: +0")
    
    # Remember this view count for comparison later
    last_view_count = initial_view_count
else:
    print("Failed to get video info. Check your API key or video ID.")
    exit()

# Keep checking views forever (until user stops the script)
while True:
    # Get latest video info
    video_info = get_video_statistics(VIDEO_ID)
    
    if video_info:
        # Get current view count
        view_count = int(video_info['statistics']['viewCount'])
        
        # Only print if views changed
        if view_count != last_view_count:
            # Extract and format the title
            title = video_info['snippet']['title']
            if len(title.split()) > 4:
                formatted_title = ' '.join(title.split()[:4]) + '...'
            else:
                formatted_title = title
            
            # Calculate how many views gained or lost
            views_gain_loss = view_count - last_view_count
            
            # Format numbers with commas
            formatted_gain_loss = locale.format_string("%+d", views_gain_loss, grouping=True)
            formatted_view_count = locale.format_string("%d", view_count, grouping=True)
            
            # Get current time
            current_time = time.strftime('%Y-%m-%d %H:%M:%S')
            
            # Print the update
            print(f"{current_time} | {formatted_title} | Current Views: {formatted_view_count} | Views Gain/Loss: {formatted_gain_loss}")
            
            # Update last_view_count for next comparison
            last_view_count = view_count
    else:
        print("Video statistics not available.")
    
    # Wait 60 seconds before checking again
    # YouTube updates views approximately every 5 minutes
    time.sleep(60)
