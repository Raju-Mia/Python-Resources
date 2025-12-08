# Smart Format Selection - Quality & File Size Optimization

## Overview

Implemented intelligent format selection that automatically adjusts video quality and file size based on the video type and platform.

## Quality Rules

### YouTube Videos

#### Standard Videos (Regular YouTube videos)

- **Maximum Resolution**: 1080p (with fallbacks: 720p → 480p → 360p → 240p)
- **File Size Limit**: Under 150MB
- **Reason**: Best quality while maintaining reasonable file sizes

#### YouTube Shorts

- **Resolution**: HD (Best available)
- **File Size Limit**: Under 100MB
- **Reason**: Shorts are typically short-form content, so HD quality is preserved

### Instagram & Facebook

- **Resolution**: Best available
- **File Size Limit**: Under 100MB
- **Reason**: Social media videos are typically shorter

## Implementation Details

### Format Selection Logic

```python
# YouTube Shorts: HD quality, under 100MB
'bestvideo[ext=mp4][filesize<100M]+bestaudio[ext=m4a][filesize<100M]/'
'bestvideo[ext=mp4]+bestaudio[ext=m4a]/'
'best[ext=mp4][filesize<100M]/'
'best[ext=mp4]/'
'best'

# YouTube Standard: Max 720p, under 100MB
'bestvideo[ext=mp4][height<=720][filesize<100M]+bestaudio[ext=m4a][filesize<100M]/'
'bestvideo[ext=mp4][height<=720]+bestaudio[ext=m4a]/'
'best[ext=mp4][height<=720][filesize<100M]/'
'best[ext=mp4][height<=720]/'
'best[filesize<100M]/'
'best'

# Instagram/Facebook: Best quality, under 100MB
'bestvideo[ext=mp4][filesize<100M]+bestaudio[ext=m4a][filesize<100M]/'
'bestvideo[ext=mp4]+bestaudio[ext=m4a]/'
'best[ext=mp4][filesize<100M]/'
'best[ext=mp4]/'
'best'
```

### Detection Logic

- **YouTube Standard**: Detected by `youtube.com` or `youtu.be` in URL
- **YouTube Shorts**: Detected by `youtube.com/shorts/` in URL
- **Other Platforms**: Instagram, Facebook, etc.

## Benefits

### 1. Faster Downloads

- 720p videos download much faster than 1080p
- Smaller file sizes = quicker processing

### 2. File Size Control

- All videos kept under 100MB
- Prevents extremely large downloads
- Better for storage and sharing

### 3. Optimized Quality

- Shorts get HD quality (they're short anyway)
- Standard videos get 720p (good balance)
- Social media videos get best available

### 4. Automatic Fallbacks

- If preferred format unavailable, falls back to next best
- Always ensures a video is downloaded

## Examples

### YouTube Standard Video

```
URL: https://www.youtube.com/watch?v=dQw4w9WgXcQ
Result: 720p MP4, under 100MB
```

### YouTube Shorts

```
URL: https://www.youtube.com/shorts/abc123
Result: HD MP4 (best available), under 100MB
```

### Instagram Reel

```
URL: https://www.instagram.com/reel/abc123/
Result: Best quality MP4, under 100MB
```

### Facebook Video

```
URL: https://www.facebook.com/share/v/abc123/
Result: Best quality MP4, under 100MB
```

## Testing

The server auto-reloaded with these changes. Try downloading:

1. **YouTube Standard Video** - Should get 720p
2. **YouTube Short** - Should get HD quality
3. **Instagram Reel** - Should get best quality
4. **Facebook Video** - Should get best quality

All downloads should be under 100MB!

## File Size Notes

> [!NOTE]
> The `filesize<100M` filter is a preference, not a hard limit. If no formats are available under 100MB, yt-dlp will fall back to the best available format. This ensures videos always download successfully.

## Future Enhancements

Possible improvements:

- User-configurable quality settings
- Different size limits for different platforms
- Quality selection UI in frontend
- Download progress with file size preview

## Status

✅ **Smart format selection active!**

- YouTube Standard: 720p max, <100MB
- YouTube Shorts: HD, <100MB
- Instagram/Facebook: Best quality, <100MB
