import qrcode
import io
import base64
from django.shortcuts import render, get_object_or_404
from django.http import HttpResponse
from django.utils import timezone
from apps.events.models import Event


def landing_page(request):
    """Homepage da plataforma"""
    context = {
        'emojis_list': ['📸', '💍', '🥂', '🎉', '💃', '💫', '🌸', '✨'],
    }
    return render(request, 'events/landing.html', context)


def event_page(request, slug):
    """Página principal do evento"""
    event = get_object_or_404(Event, slug=slug)
    now = timezone.now()

    context = {
        'event': event,
        'now': now,
        'recent_media': event.media.filter(status='aprovado')[:6],
        'total_photos': event.media.filter(status='aprovado', media_type='foto').count(),
        'total_videos': event.media.filter(status='aprovado', media_type='video').count(),
    }
    return render(request, 'events/event_page.html', context)


def generate_qr_code(request, slug):
    """Gera QR Code para o evento"""
    event = get_object_or_404(Event, slug=slug)

    upload_url = request.build_absolute_uri(event.upload_url)

    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_H,
        box_size=10,
        border=4,
    )
    qr.add_data(upload_url)
    qr.make(fit=True)

    img = qr.make_image(fill_color="#1a1a2e", back_color="white")

    buffer = io.BytesIO()
    img.save(buffer, format='PNG')
    buffer.seek(0)

    response = HttpResponse(buffer, content_type='image/png')
    response['Content-Disposition'] = f'attachment; filename="qrcode-{slug}.png"'
    return response
