from django.urls import path
from . import views

urlpatterns = [
    path('media/<uuid:media_id>/like/', views.toggle_like, name='api_toggle_like'),
]
