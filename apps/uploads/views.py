import cloudinary.uploader
import json
from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from django.utils.decorators import method_decorator
from django.views import View
from apps.events.models import Event
from apps.uploads.models import Media


class UploadPageView(View):
    def get(self, request, slug):
        event = get_object_or_404(Event, slug=slug, status='ativo')
        context = {
            'event': event,
            'categories': event.categories.all() if hasattr(event, 'categories') else [],
        }
        return render(request, 'uploads/upload_page.html', context)


@method_decorator(csrf_exempt, name='dispatch')
class UploadMediaView(View):
    def post(self, request, slug):
        event = get_object_or_404(Event, slug=slug, status='ativo')

        files = request.FILES.getlist('files')
        uploader_name = request.POST.get('uploader_name', '')
        uploader_message = request.POST.get('uploader_message', '')
        category = request.POST.get('category', 'geral')

        if not files:
            return JsonResponse({'error': 'Nenhum arquivo enviado'}, status=400)

        uploaded = []
        errors = []

        for file in files:
            try:
                # Determine resource type
                content_type = file.content_type or ''
                resource_type = 'video' if content_type.startswith('video') else 'image'
                media_type = 'video' if resource_type == 'video' else 'foto'

                if media_type == 'video' and not event.allow_video:
                    errors.append(f'{file.name}: vídeos não permitidos neste evento')
                    continue

                # Upload to Cloudinary
                folder = f"memorias/{event.slug}"
                upload_result = cloudinary.uploader.upload(
                    file,
                    folder=folder,
                    resource_type=resource_type,
                    quality='auto',
                    fetch_format='auto',
                    eager=[
                        {'width': 400, 'height': 400, 'crop': 'fill', 'quality': 'auto'},
                    ] if resource_type == 'image' else [],
                )

                # Build thumbnail URL
                public_id = upload_result.get('public_id', '')
                secure_url = upload_result.get('secure_url', '')
                thumb_url = ''
                if resource_type == 'image' and '/upload/' in secure_url:
                    thumb_url = secure_url.replace(
                        '/upload/',
                        '/upload/c_fill,w_400,h_400,q_auto,f_auto/'
                    )

                # Create Media object
                media = Media.objects.create(
                    event=event,
                    media_type=media_type,
                    category=category,
                    status='pendente' if event.require_approval else 'aprovado',
                    cloudinary_public_id=public_id,
                    cloudinary_url=secure_url,
                    thumbnail_url=thumb_url,
                    file_size=upload_result.get('bytes', 0),
                    width=upload_result.get('width', 0),
                    height=upload_result.get('height', 0),
                    uploader_name=uploader_name,
                    uploader_message=uploader_message,
                )

                uploaded.append({
                    'id': str(media.id),
                    'url': secure_url,
                    'thumbnail': thumb_url,
                    'type': media_type,
                    'status': media.status,
                })

            except Exception as e:
                errors.append(f'{file.name}: {str(e)}')

        return JsonResponse({
            'success': True,
            'uploaded': uploaded,
            'errors': errors,
            'total': len(uploaded),
        })


@csrf_exempt
@require_http_methods(['POST'])
def toggle_like(request, media_id):
    from apps.uploads.models import Media, MediaLike
    media = get_object_or_404(Media, id=media_id)

    if not request.session.session_key:
        request.session.create()

    session_key = request.session.session_key
    like, created = MediaLike.objects.get_or_create(
        media=media,
        session_key=session_key
    )

    if not created:
        like.delete()
        media.likes_count = max(0, media.likes_count - 1)
        liked = False
    else:
        media.likes_count += 1
        liked = True

    media.save(update_fields=['likes_count'])

    return JsonResponse({'liked': liked, 'count': media.likes_count})
