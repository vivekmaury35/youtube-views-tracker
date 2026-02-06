"""
Extra: Autoclick Demo
- Automatically clicks mouse when views reach a target

This is a bonus feature I learned during the project.
Uses pyautogui library to simulate mouse clicks.

Use case: Trigger an action (like taking a screenshot or
clicking a button) when a video reaches a certain view count.
"""

import time
import requests
import locale
import pyautogui
from config import API_KEYS, VIDEO_IDS

# Set locale for comma formatting
locale.setlocale(locale.LC_ALL, 'en_US')

# Get API key and video ID from config.py (kept secure, not hardcoded)
API_KEY = API_KEYS[0]
VIDEO_ID = VIDEO_IDS[0]

# When views reach this number, click the mouse
VIEW_TARGET = 1000000


def get_video_statistics(video_id):
    """
    Fetch video info from YouTube API.
    Returns None if there's an error.
    """
    url = f'https://www.googleapis.com/youtube/v3/videos?part=snippet,statistics&id={video_id}&key={API_KEY}'
    
    try:
        response = requests.get(url, headers={'Accept': 'application/json'})
        if response.status_code == 200:
            data = response.json()
            if 'items' in data and data['items']:
                return data['items'][0]
    except requests.exceptions.RequestException:
        return None
    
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
    
    # Format view count
    formatted_view_count = locale.format_string("%d", initial_view_count, grouping=True)
    
    # Get current time
    current_time = time.strftime('%Y-%m-%d %H:%M:%S')
    
    # Print initial stats
    print(f"{current_time} | {formatted_title} | Current Views: {formatted_view_count} | Views Gain/Loss: +0")
    
    # Remember this view count
    last_view_count = initial_view_count
else:
    print("Failed to get initial video info")
    exit()

# Keep checking views
while True:
    video_info = get_video_statistics(VIDEO_ID)
    
    if video_info:
        # Get current view count
        view_count = int(video_info['statistics']['viewCount'])
        
        # Only print if views changed
        if view_count != last_view_count:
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
            last_view_count = view_count
            
            # Check if target reached
            if view_count >= VIEW_TARGET:
                # AUTOCLICK! Simulates clicking the mouse
                pyautogui.click()
                print(f"Target {VIEW_TARGET:,} reached - autoclick executed!")
                break  # Stop the script
    else:
        print("Video statistics not available.")
    
    # Wait 1 minute before checking again
    time.sleep(60)


if __name__ == "__main__":
    main()
