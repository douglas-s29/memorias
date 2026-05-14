from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from django.utils.text import slugify
from django.db.models import Count, Sum
from apps.events.models import Event, Plan
from apps.uploads.models import Media
import uuid


@login_required
def dashboard_home(request):
    events = Event.objects.filter(owner=request.user)
    plan = getattr(request.user, 'plan', None)

    total_media = Media.objects.filter(event__owner=request.user).count()
    total_storage = Media.objects.filter(
        event__owner=request.user
    ).aggregate(total=Sum('file_size'))['total'] or 0

    context = {
        'events': events,
        'plan': plan,
        'total_media': total_media,
        'total_storage_mb': round(total_storage / (1024 * 1024), 2),
        'total_storage_gb': round(total_storage / (1024 * 1024 * 1024), 3),
    }
    return render(request, 'dashboard/home.html', context)


@login_required
def event_dashboard(request, slug):
    event = get_object_or_404(Event, slug=slug, owner=request.user)
    media_qs = event.media.all()

    context = {
        'event': event,
        'media': media_qs,
        'total': media_qs.count(),
        'approved': media_qs.filter(status='aprovado').count(),
        'pending': media_qs.filter(status='pendente').count(),
        'photos': media_qs.filter(media_type='foto').count(),
        'videos': media_qs.filter(media_type='video').count(),
        'by_category': media_qs.values('category').annotate(count=Count('id')),
        'storage_mb': event.total_storage_mb,
        'upload_url': request.build_absolute_uri(event.upload_url),
    }
    return render(request, 'dashboard/event_dashboard.html', context)


@login_required
def create_event(request):
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        event_type = request.POST.get('event_type', 'casamento')
        date = request.POST.get('date')
        description = request.POST.get('description', '')
        venue = request.POST.get('venue', '')
        custom_message = request.POST.get('custom_message', '')
        cover_image_url = request.POST.get('cover_image_url', '')

        if not name or not date:
            messages.error(request, 'Nome e data são obrigatórios.')
            return redirect('dashboard:create_event')

        # Generate unique slug
        base_slug = slugify(name)
        slug = base_slug
        counter = 1
        while Event.objects.filter(slug=slug).exists():
            slug = f"{base_slug}-{counter}"
            counter += 1

        event = Event.objects.create(
            owner=request.user,
            name=name,
            slug=slug,
            event_type=event_type,
            date=date,
            description=description,
            venue=venue,
            custom_message=custom_message or 'Querido convidado, compartilhe seus momentos especiais conosco! 💛',
            cover_image_url=cover_image_url,
            status='ativo',
        )

        messages.success(request, f'Evento "{name}" criado com sucesso!')
        return redirect('dashboard:event_dashboard', slug=event.slug)

    return render(request, 'dashboard/create_event.html')


@login_required
@require_POST
def approve_media(request, media_id):
    media = get_object_or_404(Media, id=media_id, event__owner=request.user)
    media.status = 'aprovado'
    media.save()
    return JsonResponse({'success': True})


@login_required
@require_POST
def reject_media(request, media_id):
    media = get_object_or_404(Media, id=media_id, event__owner=request.user)
    media.status = 'rejeitado'
    media.save()
    return JsonResponse({'success': True})


@login_required
@require_POST
def delete_media(request, media_id):
    media = get_object_or_404(Media, id=media_id, event__owner=request.user)
    media.delete()
    return JsonResponse({'success': True})
