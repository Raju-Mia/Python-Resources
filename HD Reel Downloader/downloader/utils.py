"""
Utility functions for video downloading using yt-dlp
"""
import yt_dlp
import os
import re
from pathlib import Path
from django.conf import settings


class VideoDownloader:
    """
    Video downloader class using yt-dlp
    """
    
    # Platform detection patterns
    PLATFORMS = {
        'youtube': {
            'name': 'YouTube',
            'patterns': [
                r'(?:youtube\.com/watch\?v=|youtu\.be/|youtube\.com/shorts/)',
            ],
        },
        'facebook': {
            'name': 'Facebook',
            'patterns': [
                r'facebook\.com/.*/videos/',
                r'facebook\.com/reel/',
                r'facebook\.com/share/v/',
                r'fb\.watch/',
                r'facebook\.com/watch',
                r'facebook\.com/.*/(videos|reel)/',
            ],
        },
        'instagram': {
            'name': 'Instagram',
            'patterns': [
                r'instagram\.com/p/',
                r'instagram\.com/reel/',
                r'instagram\.com/tv/',
            ],
        },
    }
    
    @staticmethod
    def detect_platform(url):
        """
        Detect the platform from URL
        """
        for platform_key, platform_data in VideoDownloader.PLATFORMS.items():
            for pattern in platform_data['patterns']:
                if re.search(pattern, url, re.IGNORECASE):
                    return platform_data['name']
        return None
    
    @staticmethod
    def get_video_info(url):
        """
        Get video information without downloading
        """
        ydl_opts = {
            'quiet': True,
            'no_warnings': True,
            'extract_flat': False,
        }
        
        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=False)
                
                # Extract relevant information
                video_info = {
                    'title': info.get('title', 'Unknown'),
                    'thumbnail': info.get('thumbnail', ''),
                    'duration': info.get('duration', 0),
                    'uploader': info.get('uploader', 'Unknown'),
                    'platform': VideoDownloader.detect_platform(url),
                    'formats_available': len(info.get('formats', [])),
                }
                
                return {
                    'success': True,
                    'data': video_info
                }
        except Exception as e:
            return {
                'success': False,
                'error': str(e)
            }
    
    @staticmethod
    def download_video(url, output_path=None):
        """
        Download video with smart format selection based on platform and video type
        Checks 1080p file size first, downloads 720p if >500MB
        """
        if output_path is None:
            output_path = settings.MEDIA_ROOT
        
        # Ensure output directory exists
        Path(output_path).mkdir(parents=True, exist_ok=True)
        
        # Output template for downloaded file with length limit
        # Limit filename to 200 characters to avoid "File name too long" errors
        output_template = os.path.join(output_path, '%(title).200B.%(ext)s')
        
        # Detect if it's a YouTube URL
        is_youtube = bool(re.search(r'(?:youtube\.com|youtu\.be)', url, re.IGNORECASE))
        is_youtube_short = bool(re.search(r'youtube\.com/shorts/', url, re.IGNORECASE))
        
        # Smart format selection based on platform and video type
        if is_youtube and not is_youtube_short:
            # YouTube Standard Videos: Check 1080p size first
            print("\n" + "="*60)
            print("🎬 YOUTUBE VIDEO DETECTED - Checking quality options...")
            print("="*60)
            
            try:
                # First, get video info to check available formats and sizes
                info_opts = {
                    'quiet': True,
                    'no_warnings': True,
                    'extract_flat': False,
                }
                
                with yt_dlp.YoutubeDL(info_opts) as ydl:
                    info = ydl.extract_info(url, download=False)
                    formats = info.get('formats', [])
                    
                    # Find best 1080p video and best audio
                    best_1080p_video = None
                    best_1080p_video_size = 0
                    best_audio = None
                    best_audio_size = 0
                    
                    # Also check for combined 1080p format
                    best_1080p_combined = None
                    best_1080p_combined_size = 0
                    
                    for fmt in formats:
                        height = fmt.get('height', 0)
                        filesize = fmt.get('filesize') or fmt.get('filesize_approx', 0)
                        vcodec = fmt.get('vcodec', 'none')
                        acodec = fmt.get('acodec', 'none')
                        ext = fmt.get('ext', '')
                        
                        # Check for 1080p video stream
                        if height == 1080 and vcodec != 'none' and acodec == 'none' and filesize:
                            if filesize > best_1080p_video_size:
                                best_1080p_video_size = filesize
                                best_1080p_video = fmt
                        
                        # Check for best audio stream
                        if vcodec == 'none' and acodec != 'none' and filesize:
                            if filesize > best_audio_size:
                                best_audio_size = filesize
                                best_audio = fmt
                        
                        # Check for combined 1080p format (video+audio in one file)
                        if height == 1080 and vcodec != 'none' and acodec != 'none' and filesize:
                            if filesize > best_1080p_combined_size:
                                best_1080p_combined_size = filesize
                                best_1080p_combined = fmt
                    
                    # Calculate total size (video + audio)
                    total_1080p_size = best_1080p_video_size + best_audio_size
                    
                    # Use combined format size if available and larger
                    if best_1080p_combined_size > 0:
                        total_1080p_size = max(total_1080p_size, best_1080p_combined_size)
                    
                    # Convert bytes to MB
                    size_mb = total_1080p_size / (1024 * 1024) if total_1080p_size else 0
                    
                    print(f"\n📊 1080p Total Size (Video + Audio): {size_mb:.2f} MB")
                    if best_1080p_video_size > 0 and best_audio_size > 0:
                        print(f"   └─ Video: {best_1080p_video_size / (1024 * 1024):.2f} MB")
                        print(f"   └─ Audio: {best_audio_size / (1024 * 1024):.2f} MB")
                    print(f"📏 Size Limit: 500 MB")
                    
                    # Debug: Show available formats
                    print(f"\n🔍 Available formats:")
                    available_heights = set()
                    for fmt in formats:
                        height = fmt.get('height', 0)
                        if height and height >= 360:
                            available_heights.add(height)
                    print(f"   Resolutions: {sorted(available_heights, reverse=True)}")
                    
                    if size_mb > 0 and size_mb <= 500:
                        print(f"✅ 1080p is under 500MB - Downloading 1080p quality!")
                        
                        # Use flexible format selection that works with YouTube's restrictions
                        # Avoid specific format IDs that may be restricted
                        format_string = (
                            'bestvideo[height=1080][ext=mp4]+bestaudio[ext=m4a]/'
                            'bestvideo[height=1080]+bestaudio/'
                            'best[height=1080][ext=mp4]/'
                            'bestvideo[height<=1080][ext=mp4]+bestaudio[ext=m4a]/'
                            'bestvideo[height<=1080]+bestaudio/'
                            'best[height<=1080]/'
                            'best'
                        )
                        print(f"   Using flexible format selection for 1080p")
                    else:
                        if size_mb > 500:
                            print(f"⚠️  1080p exceeds 500MB ({size_mb:.2f} MB)")
                            print(f"📉 Downloading 720p quality instead...")
                        else:
                            print(f"ℹ️  1080p size unknown - Trying 720p for safety")
                        
                        format_string = (
                            'bestvideo[height=720][ext=mp4]+bestaudio[ext=m4a]/'
                            'bestvideo[height=720]+bestaudio/'
                            'best[height=720][ext=mp4]/'
                            'bestvideo[height<=720][ext=mp4]+bestaudio[ext=m4a]/'
                            'bestvideo[height<=720]+bestaudio/'
                            'best[height<=720]/'
                            'best'
                        )
                        print(f"   Using flexible format selection for 720p")
                    
                    print("="*60 + "\n")
                    
            except Exception as e:
                print(f"⚠️  Could not check file size: {e}")
                print("📥 Downloading with default 1080p format...")
                format_string = (
                    'bestvideo[ext=mp4][height<=1080][filesize<500M]+bestaudio[ext=m4a][filesize<500M]/'
                    'bestvideo[ext=mp4][height<=720]+bestaudio[ext=m4a]/'
                    'best[ext=mp4][height<=1080]/'
                    'best'
                )
        
        elif is_youtube_short:
            # YouTube Shorts: HD quality (best available), under 100MB
            format_string = (
                'bestvideo[ext=mp4][filesize<100M]+bestaudio[ext=m4a][filesize<100M]/'
                'bestvideo[ext=mp4]+bestaudio[ext=m4a]/'
                'best[ext=mp4][filesize<100M]/'
                'best[ext=mp4]/'
                'best'
            )
        else:
            # Instagram, Facebook, and other platforms: Best quality under 100MB
            format_string = (
                'bestvideo[ext=mp4][filesize<100M]+bestaudio[ext=m4a][filesize<100M]/'
                'bestvideo[ext=mp4]+bestaudio[ext=m4a]/'
                'best[ext=mp4][filesize<100M]/'
                'best[ext=mp4]/'
                'best'
            )
        
        # yt-dlp options
        ydl_opts = {
            'format': format_string,
            'outtmpl': output_template,
            'quiet': False,
            'no_warnings': False,
            'merge_output_format': 'mp4',
            # Prefer free formats
            'prefer_free_formats': True,
            # Only download single video, not playlists
            'noplaylist': True,
            # Anti-throttling options for YouTube
            'extractor_args': {
                'youtube': {
                    'player_client': ['android', 'web'],
                    'skip': ['hls', 'dash']
                }
            },
            # User agent to avoid detection
            'http_headers': {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
            },
            # Post-processing
            'postprocessors': [{
                'key': 'FFmpegVideoConvertor',
                'preferedformat': 'mp4',
            }],
            # Don't abort on errors, try to continue
            'ignoreerrors': False,
            'no_abort_on_error': False,
        }
        
        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                # Extract info first
                info = ydl.extract_info(url, download=False)
                video_title = info.get('title', 'video')
                
                # Download the video
                ydl.download([url])
                
                # Construct the expected filename
                filename = ydl.prepare_filename(info)
                
                # Handle potential file extension changes
                if not os.path.exists(filename):
                    # Try with .mp4 extension
                    base_name = os.path.splitext(filename)[0]
                    filename = base_name + '.mp4'
                
                if os.path.exists(filename):
                    return {
                        'success': True,
                        'filepath': filename,
                        'filename': os.path.basename(filename),
                        'title': video_title
                    }
                else:
                    return {
                        'success': False,
                        'error': 'Downloaded file not found'
                    }
                    
        except Exception as e:
            return {
                'success': False,
                'error': str(e)
            }
    
    @staticmethod
    def validate_url(url):
        """
        Validate if URL is supported
        """
        platform = VideoDownloader.detect_platform(url)
        if platform:
            return {
                'valid': True,
                'platform': platform
            }
        return {
            'valid': False,
            'error': 'Unsupported platform. Please use YouTube, Facebook, or Instagram video links.'
        }
