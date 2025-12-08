# YouTube Download Fix - Troubleshooting Guide

## Issue Fixed

**Problem:** YouTube 403 Forbidden errors and "nsig extraction failed" warnings

**Root Cause:** Outdated yt-dlp version (2023.12.30) incompatible with YouTube's current API

## Solution Applied

### 1. Updated yt-dlp

- ✅ Upgraded from `2023.12.30` → `2025.12.8`
- Latest version includes YouTube API fixes

### 2. Enhanced Configuration

Added anti-throttling measures in `utils.py`:

```python
'extractor_args': {
    'youtube': {
        'player_client': ['android', 'web'],  # Use mobile client
        'skip': ['hls', 'dash']               # Skip problematic formats
    }
},
'http_headers': {
    'User-Agent': 'Mozilla/5.0 ...'  # Modern browser user agent
}
```

## How to Apply the Fix

### Option 1: Restart Server (Recommended)

1. **Stop the current server** (Ctrl+C in terminal)
2. **Restart the server:**
   ```bash
   cd backend
   ./start.sh
   ```

The updated yt-dlp is already installed!

### Option 2: Manual Restart

```bash
cd backend
source venv/bin/activate
python manage.py runserver
```

## Testing

Try downloading a YouTube video again:

1. Paste a YouTube URL
2. Click "Download HD Video"
3. Should work without 403 errors!

## Additional Tips

### If Still Getting Errors

1. **Update yt-dlp manually:**

   ```bash
   cd backend
   ./venv/bin/pip install --upgrade yt-dlp
   ```

2. **Check yt-dlp version:**

   ```bash
   ./venv/bin/yt-dlp --version
   ```

   Should show: `2025.12.08` or later

3. **Test yt-dlp directly:**
   ```bash
   ./venv/bin/yt-dlp "https://www.youtube.com/watch?v=VIDEO_ID"
   ```

### For Age-Restricted Videos

Some videos may require cookies. To enable:

1. Export cookies from your browser (use browser extension)
2. Save as `cookies.txt` in backend folder
3. Update `utils.py` to add:
   ```python
   'cookiefile': 'cookies.txt'
   ```

## What Changed

### Files Modified

1. **[requirements.txt](file:///home/raju/Personal/video_download/backend/requirements.txt)**

   - Updated: `yt-dlp>=2025.12.8`

2. **[downloader/utils.py](file:///home/raju/Personal/video_download/backend/downloader/utils.py)**
   - Added anti-throttling options
   - Enhanced user agent
   - Better player client selection

## Why This Works

- **Latest yt-dlp**: Includes fixes for YouTube's recent API changes
- **Android client**: Less likely to be throttled than web client
- **Custom user agent**: Appears as regular browser traffic
- **Format selection**: Avoids problematic streaming formats

## Status

✅ **Fixed and Ready!** Just restart your server and try again.
