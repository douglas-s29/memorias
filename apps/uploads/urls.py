# apps/uploads/urls.py
from django.urls import path
from . import views

app_name = 'uploads'

urlpatterns = [
    path('<slug:slug>/', views.UploadPageView.as_view(), name='upload_page'),
    path('<slug:slug>/enviar/', views.UploadMediaView.as_view(), name='upload_media'),
    path('like/<uuid:media_id>/', views.toggle_like, name='toggle_like'),
]
