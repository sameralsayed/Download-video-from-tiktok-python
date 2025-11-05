from yt_dlp import YoutubeDL  # pip install yt-dlp

def download_tiktok_video(url, output_path='./downloads'):
    """
    Download a TikTok video (best quality MP4).
    
    Args:
    url (str): TikTok video URL (e.g., 'https://www.tiktok.com/@username/video/VIDEO_ID').
    output_path (str): Directory to save the video (default: './downloads').
    
    Returns:
    dict: Info about the downloaded video if successful, None otherwise.
    """
    try:
        # Configure options for video download
        ydl_opts = {
            'format': 'best[ext=mp4]/best',  # Prefer MP4, fallback to best
            'outtmpl': f'{output_path}/%(uploader)s - %(title)s.%(ext)s',  # Output filename template (includes creator)
            'noplaylist': True,  # Download single video, not multiple
        }
        
        # Download the video
        with YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        
        print(f"Video downloaded successfully to {output_path}!")
        return ydl.extract_info(url, download=False)  # Return metadata
        
    except Exception as e:
        print(f"Error downloading video: {e}")
        return None

# Example usage
if __name__ == "__main__":
    VIDEO_URL = "https://www.tiktok.com/@username/video/1234567890"  # Replace with your public TikTok video URL
    download_tiktok_video(VIDEO_URL)