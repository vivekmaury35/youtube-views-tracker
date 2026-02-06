"""
Stage 2: Track Multiple Videos with Single API Key
- Single API key
- Multiple video IDs
- No exception handling yet

Learning: I can track multiple videos by looping through a list of video IDs.
"""

import time
import requests
import locale
from config import API_KEYS, VIDEO_IDS

# Set locale for comma formatting (e.g., 1,000,000 instead of 1000000)
locale.setlocale(locale.LC_ALL, 'en_US')

# Get API key and video IDs from config.py (kept secure, not hardcoded)
API_KEY = API_KEYS[0]


def get_video_statistics(video_id):
    """
    Fetch video info from YouTube API.
    Returns the video data (title, views, etc.) or None if failed.
    """
    # Build the API URL
    url = f'https://www.googleapis.com/youtube/v3/videos?part=snippet,statistics&id={video_id}&key={API_KEY}'
    
    # Make the API request
    response = requests.get(url, headers={'Accept': 'application/json'})
    
    # Check if request was successful
    if response.status_code == 200:
        data = response.json()
        if 'items' in data and data['items']:
            return data['items'][0]
    return None


# ==================== MAIN CODE ====================

# Dictionary to store last view count for each video
# Example: {'ic8j13piAhQ': 1000000, 'VuG7ge_8I2Y': 500000}
last_view_counts = {}

# Get initial view counts for all videos
for video_id in VIDEO_IDS:
    video_info = get_video_statistics(video_id)
    
    if video_info:
        # Get view count
        view_count = int(video_info['statistics']['viewCount'])
        
        # Extract and format the title (first 4 words only)
        title = video_info['snippet']['title']
        if len(title.split()) > 4:
            formatted_title = ' '.join(title.split()[:4]) + '...'
        else:
            formatted_title = title
        
        # Format view count with commas
        formatted_view_count = locale.format_string("%d", view_count, grouping=True)
        
        # Get current time
        current_time = time.strftime('%Y-%m-%d %H:%M:%S')
        
        # Print initial stats
        print(f"{current_time} | {formatted_title} | Current Views: {formatted_view_count} | Views Gain/Loss: +0")
        
        # Store this view count for later comparison
        last_view_counts[video_id] = view_count
    else:
        last_view_counts[video_id] = None

# Keep checking views forever
while True:
    # Loop through each video
    for video_id in VIDEO_IDS:
        video_info = get_video_statistics(video_id)
        
        if video_info:
            # Get current view count
            view_count = int(video_info['statistics']['viewCount'])
            
            # Get last known view count for this video
            last_view_count = last_view_counts[video_id]
            
            # Only print if views changed
            if last_view_count is None or view_count != last_view_count:
                # Only show gain/loss if we have a previous count
                if last_view_count is not None:
                    # Extract and format the title
                    title = video_info['snippet']['title']
                    if len(title.split()) > 4:
                        formatted_title = ' '.join(title.split()[:4]) + '...'
                    else:
                        formatted_title = title
                    
                    # Calculate views gained or lost
                    views_gain_loss = view_count - last_view_count
                    
                    # Format numbers with commas
                    formatted_gain_loss = locale.format_string("%+d", views_gain_loss, grouping=True)
                    formatted_view_count = locale.format_string("%d", view_count, grouping=True)
                    
                    # Get current time
                    current_time = time.strftime('%Y-%m-%d %H:%M:%S')
                    
                    # Print the update
                    print(f"{current_time} | {formatted_title} | Current Views: {formatted_view_count} | Views Gain/Loss: {formatted_gain_loss}")
                
                # Update stored view count
                last_view_counts[video_id] = view_count
        else:
            print(f"{time.strftime('%Y-%m-%d %H:%M:%S')} | Video ID: {video_id} | Video statistics not available.")
    
    # Wait 60 seconds before checking again
    time.sleep(60)
