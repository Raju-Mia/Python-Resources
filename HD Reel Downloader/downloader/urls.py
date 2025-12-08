"""
URL configuration for downloader app
"""
from django.urls import path
from . import views

urlpatterns = [
    path('health/', views.health_check, name='health_check'),
    path('video-info/', views.video_info, name='video_info'),
    path('download/', views.download_video, name='download_video'),
]
