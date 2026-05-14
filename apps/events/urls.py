# apps/events/urls.py
from django.urls import path
from . import views

app_name = 'events'

urlpatterns = [
    path('', views.landing_page, name='landing'),
    path('e/<slug:slug>/', views.event_page, name='event_page'),
    path('e/<slug:slug>/qrcode/', views.generate_qr_code, name='qr_code'),
]
