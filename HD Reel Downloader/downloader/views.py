"""
API Views for video downloader
"""
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.http import FileResponse, HttpResponse
from .utils import VideoDownloader
import os
import mimetypes


@api_view(['POST'])
def video_info(request):
    """
    Get video information without downloading
    POST /api/video-info/
    Body: { "url": "video_url" }
    """
    url = request.data.get('url')
    
    if not url:
        return Response(
            {'error': 'URL is required'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    # Validate URL
    validation = VideoDownloader.validate_url(url)
    if not validation['valid']:
        return Response(
            {'error': validation['error']},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    # Get video info
    result = VideoDownloader.get_video_info(url)
    
    if result['success']:
        return Response(result['data'], status=status.HTTP_200_OK)
    else:
        return Response(
            {'error': result['error']},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )


@api_view(['POST'])
def download_video(request):
    """
    Download video and return file
    POST /api/download/
    Body: { "url": "video_url" }
    """
    url = request.data.get('url')
    
    if not url:
        return Response(
            {'error': 'URL is required'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    # Validate URL
    validation = VideoDownloader.validate_url(url)
    if not validation['valid']:
        return Response(
            {'error': validation['error']},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    # Download video
    result = VideoDownloader.download_video(url)
    
    if result['success']:
        filepath = result['filepath']
        filename = result['filename']
        
        # Check if file exists
        if not os.path.exists(filepath):
            return Response(
                {'error': 'Downloaded file not found'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
        
        # Determine content type
        content_type, _ = mimetypes.guess_type(filepath)
        if content_type is None:
            content_type = 'application/octet-stream'
        
        # Open and return file with automatic cleanup
        try:
            # Create a custom FileResponse that deletes file after sending
            class CleanupFileResponse(FileResponse):
                def close(self):
                    super().close()
                    # Delete the file after response is sent
                    try:
                        if os.path.exists(filepath):
                            os.remove(filepath)
                            print(f"🗑️  Cleaned up temporary file: {filename}")
                    except Exception as e:
                        print(f"⚠️  Could not delete file {filename}: {e}")
            
            file_handle = open(filepath, 'rb')
            response = CleanupFileResponse(file_handle, content_type=content_type)
            response['Content-Disposition'] = f'attachment; filename="{filename}"'
            response['Content-Length'] = os.path.getsize(filepath)
            
            print(f"📤 Sending file to user: {filename} ({os.path.getsize(filepath) / (1024*1024):.2f} MB)")
            print(f"🗑️  File will be auto-deleted after download completes")
            
            return response
        except Exception as e:
            return Response(
                {'error': f'Error serving file: {str(e)}'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
    else:
        return Response(
            {'error': result['error']},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )


@api_view(['GET'])
def health_check(request):
    """
    Health check endpoint
    GET /api/health/
    """
    return Response(
        {
            'status': 'ok',
            'message': 'Video Downloader API is running'
        },
        status=status.HTTP_200_OK
    )
