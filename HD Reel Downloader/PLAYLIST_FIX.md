# Playlist URL Fix - No Playlist Download

## Issue Explained

When you paste a YouTube URL with `&list=` parameter (playlist/mix), yt-dlp tries to download the **entire playlist** instead of just the single video.

### Example Problem URL

```
https://www.youtube.com/watch?v=3LkmevzULK0&list=RD3LkmevzULK0&start_radio=1
                                           ^^^^^^^^^^^^^^^^^^^^^^^^
                                           This causes playlist download!
```

This URL triggered downloading **1,603 videos** from the YouTube Mix!

## Solution Applied

Added `'noplaylist': True` to yt-dlp configuration.

### What This Does

- ✅ **With playlist URL**: Downloads only the single video (ignores playlist)
- ✅ **With regular URL**: Downloads the video normally
- ✅ **Prevents accidental mass downloads**

### Before Fix

```
[download] Downloading playlist: Mix - ...
[youtube:tab] Playlist: Downloading 1603 items of 1603
[download] Downloading item 1 of 1603
[download] Downloading item 2 of 1603
...
```

### After Fix

```
[youtube] Extracting URL: https://www.youtube.com/watch?v=3LkmevzULK0
[youtube] 3LkmevzULK0: Downloading webpage
[info] 3LkmevzULK0: Downloading 1 format(s): 18
[download] Destination: /path/to/video.mp4
```

## URL Examples

### ✅ Now Works With All These Formats

**Regular video:**

```
https://www.youtube.com/watch?v=VIDEO_ID
```

**Video from playlist (downloads only the video):**

```
https://www.youtube.com/watch?v=VIDEO_ID&list=PLAYLIST_ID
```

**YouTube Mix/Radio (downloads only the video):**

```
https://www.youtube.com/watch?v=VIDEO_ID&list=RD...&start_radio=1
```

**YouTube Shorts:**

```
https://www.youtube.com/shorts/SHORT_ID
```

## How to Get Clean URLs

If you want to avoid playlist parameters:

1. **Right-click on video** → Copy video URL
2. **Or remove** `&list=...` from the URL manually
3. **Or just paste as-is** - now works either way!

## Status

✅ **Fixed!** The app now only downloads the single video, even if you paste a playlist URL.

No restart needed - Django auto-reloaded the changes!
