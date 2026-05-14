# apps/dashboard/urls.py
from django.urls import path
from . import views

app_name = 'dashboard'

urlpatterns = [
    path('', views.dashboard_home, name='home'),
    path('criar-evento/', views.create_event, name='create_event'),
    path('evento/<slug:slug>/', views.event_dashboard, name='event_dashboard'),
    path('media/<uuid:media_id>/aprovar/', views.approve_media, name='approve_media'),
    path('media/<uuid:media_id>/rejeitar/', views.reject_media, name='reject_media'),
    path('media/<uuid:media_id>/excluir/', views.delete_media, name='delete_media'),
]
