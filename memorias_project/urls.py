from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('apps.events.urls')),
    path('accounts/', include('apps.accounts.urls')),
    path('dashboard/', include('apps.dashboard.urls')),
    path('upload/', include('apps.uploads.urls')),
    path('galeria/', include('apps.gallery.urls')),
    path('api/', include('apps.uploads.api_urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
