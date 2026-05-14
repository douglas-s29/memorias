from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from apps.events.models import Event
from apps.uploads.models import Media


def gallery_page(request, slug):
    event = get_object_or_404(Event, slug=slug)
    category = request.GET.get('category', 'all')

    media_qs = event.media.filter(status='aprovado')
    if category != 'all':
        media_qs = media_qs.filter(category=category)

    context = {
        'event': event,
        'media': media_qs[:48],
        'total': event.media.filter(status='aprovado').count(),
        'current_category': category,
        'categories': [
            ('all', 'Todos'),
            ('cerimonia', '💍 Cerimônia'),
            ('festa', '🎉 Festa'),
            ('making_of', '💄 Making Of'),
            ('pista', '🕺 Pista'),
            ('geral', '📸 Geral'),
        ],
    }
    return render(request, 'gallery/gallery.html', context)


def gallery_api(request, slug):
    """API endpoint for real-time gallery updates"""
    event = get_object_or_404(Event, slug=slug)
    category = request.GET.get('category', 'all')
    since_id = request.GET.get('since')

    media_qs = event.media.filter(status='aprovado')

    if category != 'all':
        media_qs = media_qs.filter(category=category)

    if since_id:
        # Return only media newer than the given id
        from datetime import datetime
        try:
            since_media = Media.objects.get(id=since_id)
            media_qs = media_qs.filter(uploaded_at__gt=since_media.uploaded_at)
        except Media.DoesNotExist:
            pass

    media_list = []
    for m in media_qs[:20]:
        media_list.append({
            'id': str(m.id),
            'url': m.cloudinary_url,
            'thumbnail': m.thumb_url,
            'type': m.media_type,
            'category': m.category,
            'uploader_name': m.uploader_name,
            'likes': m.likes_count,
            'uploaded_at': m.uploaded_at.isoformat(),
        })

    return JsonResponse({'media': media_list, 'total': event.media.filter(status='aprovado').count()})


def slideshow_view(request, slug):
    """Slideshow para TV/Projetor"""
    event = get_object_or_404(Event, slug=slug)
    media = event.media.filter(status='aprovado', media_type='foto')
    return render(request, 'gallery/slideshow.html', {'event': event, 'media': media})
