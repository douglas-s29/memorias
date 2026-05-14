# apps/gallery/urls.py
from django.urls import path
from . import views

app_name = 'gallery'

urlpatterns = [
    path('<slug:slug>/', views.gallery_page, name='gallery'),
    path('<slug:slug>/api/', views.gallery_api, name='gallery_api'),
    path('<slug:slug>/slideshow/', views.slideshow_view, name='slideshow'),
]
