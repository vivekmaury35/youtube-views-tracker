"""
Stage 5: Multiple API Keys with Buffer Rotation
- Multiple API keys (to avoid rate limits)
- Multiple video IDs
- Buffer rotation system

Learning: YouTube API has daily limits. If you make too many requests
with one API key, you get blocked. Solution: Use multiple API keys
and rotate between them like a circular queue.
"""

import time
import requests
import locale
from config import API_KEYS, VIDEO_IDS

# Set locale for comma formatting
locale.setlocale(locale.LC_ALL, 'en_US')

# Get credentials from config.py (kept secure, not hardcoded)

# Create a buffer (copy of API keys) for rotation
# We will pop from front, use it, then add to back
api_key_buffer = API_KEYS.copy()

# Dictionary to store last view count for each video
last_view_counts = {}


def get_video_statistics(api_key, video_id):
    """
    Fetch video info from YouTube API.
    
    Takes api_key as parameter so we can use different keys.
    """
    url = f'https://www.googleapis.com/youtube/v3/videos?part=snippet,statistics&id={video_id}&key={api_key}'
    
    response = requests.get(url, headers={'Accept': 'application/json'})
    
    if response.status_code == 200:
        data = response.json()
        if 'items' in data and data['items']:
            return data['items'][0]
        else:
            print(f"No data found for Video ID: {video_id}")
            return None
    else:
        print(f"Error fetching data for Video ID: {video_id}, Status Code: {response.status_code}")
        return None


# ==================== MAIN CODE ====================

# Get initial stats for all videos
for video_id in VIDEO_IDS:
    # Rotate API key: pop from front, push to back
    api_key = api_key_buffer.pop(0)  # Get first key
    api_key_buffer.append(api_key)    # Add it back to end
    
    video_info = get_video_statistics(api_key, video_id)
    
    if video_info:
        # Extract view count
        view_count = int(video_info['statistics']['viewCount'])
        
        # Extract and format title (first 4 words + ...)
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
        
        # Remember this view count
        last_view_counts[video_id] = view_count
    else:
        last_view_counts[video_id] = None

# Keep checking views forever
while True:
    # Loop through each video
    for video_id in VIDEO_IDS:
        # Rotate API key: pop from front, push to back
        # This spreads the load across all API keys
        api_key = api_key_buffer.pop(0)  # Get first key
        api_key_buffer.append(api_key)    # Add it back to end
        
        video_info = get_video_statistics(api_key, video_id)
        
        if video_info:
            # Get current view count
            view_count = int(video_info['statistics']['viewCount'])
            
            # Get last view count for this video
            last_view_count = last_view_counts[video_id]
            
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
                
                # Remember this view count
                last_view_counts[video_id] = view_count
        else:
            # When API fails, print error message
            current_time = time.strftime('%Y-%m-%d %H:%M:%S')
            print(f"{current_time} | Video ID: {video_id} | Video statistics not available.")
    
    # Wait 1 minute before checking again
    time.sleep(60)
