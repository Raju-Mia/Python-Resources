# Video Downloader - Django Backend

A powerful video downloader web application built with Django and yt-dlp that supports downloading videos from YouTube, Facebook, Instagram, and 1000+ other platforms.

## Features

- 🎥 Download videos from YouTube, Facebook, Instagram, and more
- 🎬 HD quality video downloads
- 🚀 Fast processing with yt-dlp
- 🎨 Beautiful, responsive UI with Bootstrap 5
- 🔒 Secure API with CORS support
- 📱 Mobile-friendly design

## Tech Stack

**Backend:**

- Django 4.2.7
- Django REST Framework
- yt-dlp (video downloader)
- django-cors-headers

**Frontend:**

- HTML5, CSS3, JavaScript
- Bootstrap 5.3.2
- Bootstrap Icons
- Google Fonts (Inter)

## Installation

1. **Navigate to backend directory:**

   ```bash
   cd backend
   ```

2. **Install system dependencies (FFmpeg):**

   ```bash
   sudo apt-get update
   sudo apt-get install -y ffmpeg
   ```

3. **Create virtual environment:**

   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

4. **Install Python dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

5. **Run migrations:**

   ```bash
   python manage.py migrate
   ```

6. **Create superuser (optional):**

   ```bash
   python manage.py createsuperuser
   ```

7. **Run development server:**

   ```bash
   python manage.py runserver
   # Or use the quick start script:
   ./start.sh
   ```

8. **Open browser:**
   Navigate to `http://localhost:8000`

## API Endpoints

### Health Check

```
GET /api/health/
```

### Get Video Info

```
POST /api/video-info/
Body: { "url": "video_url" }
```

### Download Video

```
POST /api/download/
Body: { "url": "video_url" }
```

## Usage

1. Open the application in your browser
2. Paste a video URL from YouTube, Facebook, or Instagram
3. Click "Download HD Video"
4. Wait for processing
5. Video will download automatically

## Supported Platforms

- ✅ YouTube (videos, shorts)
- ✅ Facebook (public videos)
- ✅ Instagram (posts, reels, IGTV)
- ✅ 1000+ other sites supported by yt-dlp

## Project Structure

```
backend/
├── video_downloader/       # Django project settings
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── downloader/            # Main app
│   ├── views.py          # API endpoints
│   ├── utils.py          # Video download logic
│   └── urls.py           # App URLs
├── static/               # CSS, JS files
├── templates/            # HTML templates
├── media/               # Downloaded videos (temporary)
├── manage.py
└── requirements.txt
```

## Important Notes

⚠️ **Legal Disclaimer:** This tool should only be used to download videos you have rights to or videos that are explicitly allowed to be downloaded. Respect copyright laws and platform terms of service.

⚠️ **Production Deployment:**

- Change `SECRET_KEY` in settings.py
- Set `DEBUG = False`
- Configure `ALLOWED_HOSTS`
- Use proper CORS settings
- Set up proper media file cleanup

## License

This project is for educational purposes.

## Credits

- Built with Django and yt-dlp
- UI design with Bootstrap 5
- Icons from Bootstrap Icons
