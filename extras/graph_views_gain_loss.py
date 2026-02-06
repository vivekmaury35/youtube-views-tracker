"""
Extra: Progressive Bar Chart - Views Gain/Loss Over Time
- Real-time bar chart that grows with each data point
- Fetches views every 5 minutes (300 seconds)
- Green bars = views increased
- Red bars = views decreased
- Shows gain/loss number on top of each bar
- Displays song name below the graph

This creates a beautiful, informative visualization of how
a YouTube video's views change over time.
"""

import time
import requests
import locale
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from config import API_KEYS, VIDEO_IDS

# Set locale for comma formatting
locale.setlocale(locale.LC_ALL, 'en_US')

# Get API key and video ID from config.py (kept secure, not hardcoded)
API_KEY = API_KEYS[0]
VIDEO_ID = VIDEO_IDS[0]

# How often to check views (in seconds)
# 300 seconds = 5 minutes
FETCH_INTERVAL = 300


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


def format_number(num):
    """Format number with commas (1000000 -> 1,000,000)"""
    return locale.format_string("%d", num, grouping=True)


def draw_graph(times, deltas, colors, song_title):
    """
    Draw the progressive bar chart with all data points.
    Each bar shows the gain/loss for that time period.
    """
    plt.clf()
    
    # Set figure size and style
    fig = plt.gcf()
    fig.set_size_inches(10, 7)
    
    # Set background color
    fig.patch.set_facecolor('#f5f5f5')
    plt.gca().set_facecolor('#ffffff')
    
    # Create bar positions with gaps
    bar_positions = range(len(times))
    bar_width = 0.7  # Width of bars (less than 1 creates gaps)
    
    # Draw the bars
    bars = plt.bar(bar_positions, deltas, width=bar_width, color=colors, 
                   edgecolor='black', linewidth=0.5)
    
    # Add gain/loss numbers on top of each bar
    for i, (bar, delta) in enumerate(zip(bars, deltas)):
        height = bar.get_height()
        
        # Position text above bar (or below if negative)
        if height >= 0:
            y_pos = height + max(abs(max(deltas)) * 0.02, 5)
            va = 'bottom'
        else:
            y_pos = height - max(abs(min(deltas)) * 0.02, 5)
            va = 'top'
        
        # Format the label with + or - sign
        if delta >= 0:
            label = f'+{format_number(delta)}'
        else:
            label = f'{format_number(delta)}'
        
        # Add text on top of bar
        plt.text(bar.get_x() + bar.get_width()/2, y_pos, label,
                ha='center', va=va, fontsize=9, fontweight='bold',
                color='darkgreen' if delta >= 0 else 'darkred')
    
    # Set x-axis labels (time stamps)
    plt.xticks(bar_positions, times, rotation=45, ha='right', fontsize=9)
    
    # Labels and title
    plt.xlabel('Time', fontsize=11, fontweight='bold')
    plt.ylabel('Views Gain/Loss', fontsize=11, fontweight='bold')
    plt.title('YouTube Views Gain/Loss Over Time', fontsize=14, fontweight='bold', pad=15)
    
    # Add song name below the graph
    plt.figtext(0.5, 0.02, f'Tracking: {song_title}', ha='center', fontsize=11, 
                style='italic', color='#333333',
                bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))
    
    # Add legend
    green_patch = mpatches.Patch(color='green', label='Views Gained')
    red_patch = mpatches.Patch(color='red', label='Views Lost')
    plt.legend(handles=[green_patch, red_patch], loc='upper right', fontsize=9)
    
    # Add grid for better readability
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    
    # Add a horizontal line at y=0
    plt.axhline(y=0, color='black', linestyle='-', linewidth=0.5)
    
    # Adjust layout to prevent cutting off labels
    plt.tight_layout()
    plt.subplots_adjust(bottom=0.18)
    
    # Update the display
    plt.pause(0.1)


# ==================== MAIN CODE ====================

print("=" * 60)
print("  YouTube Views Tracker - Progressive Bar Chart")
print("=" * 60)
print(f"Fetching views every {FETCH_INTERVAL} seconds ({FETCH_INTERVAL // 60} minutes)")
print()

# Lists to store data for the graph
times = []    # Time stamps like "14:30", "14:35"
deltas = []   # View changes like +100, -50, +200
colors = []   # Bar colors: green or red

# Get initial view count
video_info = get_video_statistics(VIDEO_ID)

if video_info:
    last_view_count = int(video_info['statistics']['viewCount'])
    
    # Extract song title
    song_title = video_info['snippet']['title']
    if len(song_title) > 50:
        song_title = song_title[:50] + '...'
    
    # Print initial view count immediately
    current_time = time.strftime('%Y-%m-%d %H:%M:%S')
    formatted_views = format_number(last_view_count)
    print(f"[{current_time}] Starting view count: {formatted_views}")
    print(f"Song: {song_title}")
    print("-" * 60)
else:
    print("Failed to get initial video info. Check your API key and video ID.")
    exit()

# Enable interactive mode for live updating graph
plt.ion()
plt.figure(figsize=(12, 7))

# Keep tracking forever
while True:
    # Wait for the fetch interval
    print(f"Waiting {FETCH_INTERVAL} seconds for next update...")
    time.sleep(FETCH_INTERVAL)
    
    # Fetch new data
    video_info = get_video_statistics(VIDEO_ID)
    
    if video_info is not None:
        # Get current view count
        view_count = int(video_info['statistics']['viewCount'])
        
        # Calculate the change (delta)
        delta = view_count - last_view_count
        
        # Get current time
        timestamp = time.strftime('%H:%M')
        
        # Add to our lists
        times.append(timestamp)
        deltas.append(delta)
        
        # Determine bar color
        if delta >= 0:
            colors.append('green')
            sign = '+'
        else:
            colors.append('red')
            sign = ''
        
        # Print update to console
        current_time = time.strftime('%Y-%m-%d %H:%M:%S')
        formatted_views = format_number(view_count)
        formatted_delta = format_number(delta)
        print(f"[{current_time}] Views: {formatted_views} | Change: {sign}{formatted_delta}")
        
        # Draw the updated graph
        draw_graph(times, deltas, colors, song_title)
        
        # Remember this view count for next comparison
        last_view_count = view_count
    else:
        print(f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] Failed to fetch data. Will retry...")

# Keep the plot window open (this line won't be reached in normal operation)
plt.ioff()
plt.show()
