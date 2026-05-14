from django.contrib import admin
from .models import Event, Plan, EventCategory

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ['name', 'owner', 'event_type', 'date', 'status', 'approved_media_count']
    list_filter = ['event_type', 'status']
    search_fields = ['name', 'owner__username']
    prepopulated_fields = {'slug': ('name',)}
    readonly_fields = ['id', 'access_token', 'created_at', 'updated_at']

admin.site.register(Plan)
admin.site.register(EventCategory)
