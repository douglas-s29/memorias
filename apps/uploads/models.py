import uuid
from django.db import models
from cloudinary.models import CloudinaryField
from apps.events.models import Event


class Media(models.Model):
    MEDIA_TYPES = [
        ('foto', 'Foto'),
        ('video', 'Vídeo'),
    ]

    STATUS_CHOICES = [
        ('pendente', 'Pendente'),
        ('aprovado', 'Aprovado'),
        ('rejeitado', 'Rejeitado'),
    ]

    CATEGORY_CHOICES = [
        ('cerimonia', 'Cerimônia'),
        ('festa', 'Festa'),
        ('making_of', 'Making Of'),
        ('pista', 'Pista de Dança'),
        ('geral', 'Geral'),
    ]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name='media')
    media_type = models.CharField(max_length=10, choices=MEDIA_TYPES, default='foto')
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='geral')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='aprovado')

    # File info
    file = CloudinaryField('Arquivo', resource_type='auto', blank=True, null=True)
    cloudinary_public_id = models.CharField(max_length=255, blank=True)
    cloudinary_url = models.URLField(blank=True)
    thumbnail_url = models.URLField(blank=True)
    file_size = models.BigIntegerField(default=0)  # bytes
    width = models.IntegerField(default=0)
    height = models.IntegerField(default=0)

    # Uploader info
    uploader_name = models.CharField('Nome do Convidado', max_length=100, blank=True)
    uploader_message = models.TextField('Mensagem', blank=True)

    # Engagement
    likes_count = models.IntegerField(default=0)

    uploaded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-uploaded_at']

    def __str__(self):
        return f"{self.event.name} - {self.get_media_type_display()} - {self.uploaded_at}"

    @property
    def is_photo(self):
        return self.media_type == 'foto'

    @property
    def is_video(self):
        return self.media_type == 'video'

    @property
    def display_url(self):
        if self.cloudinary_url:
            return self.cloudinary_url
        return ''

    @property
    def thumb_url(self):
        if self.thumbnail_url:
            return self.thumbnail_url
        if self.cloudinary_url:
            # Generate thumbnail via Cloudinary transformations
            url = self.cloudinary_url
            if '/upload/' in url:
                return url.replace('/upload/', '/upload/c_fill,w_400,h_400,q_auto,f_auto/')
        return ''


class MediaLike(models.Model):
    media = models.ForeignKey(Media, on_delete=models.CASCADE, related_name='likes')
    session_key = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ['media', 'session_key']
