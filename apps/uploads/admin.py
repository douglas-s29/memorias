from django.contrib import admin
from .models import Media, MediaLike

@admin.register(Media)
class MediaAdmin(admin.ModelAdmin):
    list_display = ['event', 'media_type', 'category', 'status', 'uploader_name', 'uploaded_at']
    list_filter = ['media_type', 'status', 'category']
    readonly_fields = ['id', 'uploaded_at']

admin.site.register(MediaLike)
