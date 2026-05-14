import uuid
import qrcode
import io
from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
from cloudinary.models import CloudinaryField


class Plan(models.Model):
    PLAN_CHOICES = [
        ('basico', 'Básico'),
        ('premium', 'Premium'),
        ('luxo', 'Luxo'),
    ]
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='plan')
    plan_type = models.CharField(max_length=20, choices=PLAN_CHOICES, default='basico')
    active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"{self.user.username} - {self.get_plan_type_display()}"

    @property
    def max_events(self):
        limits = {'basico': 1, 'premium': 3, 'luxo': 10}
        return limits.get(self.plan_type, 1)

    @property
    def max_storage_gb(self):
        limits = {'basico': 5, 'premium': 20, 'luxo': 100}
        return limits.get(self.plan_type, 5)


class Event(models.Model):
    EVENT_TYPES = [
        ('casamento', 'Casamento'),
        ('aniversario', 'Aniversário'),
        ('formatura', 'Formatura'),
        ('corporativo', 'Corporativo'),
        ('outro', 'Outro'),
    ]

    STATUS_CHOICES = [
        ('rascunho', 'Rascunho'),
        ('ativo', 'Ativo'),
        ('encerrado', 'Encerrado'),
    ]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='events')
    slug = models.SlugField(unique=True, max_length=100)
    name = models.CharField('Nome do Evento', max_length=200)
    event_type = models.CharField('Tipo', max_length=20, choices=EVENT_TYPES, default='casamento')
    description = models.TextField('Descrição', blank=True)
    date = models.DateTimeField('Data do Evento')
    venue = models.CharField('Local', max_length=200, blank=True)
    cover_image = CloudinaryField('Foto de Capa', blank=True, null=True)
    cover_image_url = models.URLField(blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='rascunho')

    # Configurações
    allow_video = models.BooleanField('Permitir vídeos', default=True)
    require_approval = models.BooleanField('Aprovar antes de publicar', default=False)
    allow_download = models.BooleanField('Permitir download', default=True)
    allow_likes = models.BooleanField('Permitir curtidas', default=True)
    custom_message = models.TextField('Mensagem personalizada', blank=True,
                                      default='Querido convidado, compartilhe seus momentos especiais conosco! 💛')

    # QR Code
    qr_code_url = models.URLField(blank=True)
    access_token = models.UUIDField(default=uuid.uuid4, editable=False)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.name

    @property
    def is_upcoming(self):
        return self.date > timezone.now()

    @property
    def days_until(self):
        delta = self.date - timezone.now()
        return max(0, delta.days)

    @property
    def upload_url(self):
        return f"/upload/{self.slug}/"

    @property
    def gallery_url(self):
        return f"/galeria/{self.slug}/"

    @property
    def approved_media_count(self):
        return self.media.filter(status='aprovado').count()

    @property
    def total_storage_mb(self):
        total = self.media.aggregate(
            total=models.Sum('file_size')
        )['total'] or 0
        return round(total / (1024 * 1024), 2)


class EventCategory(models.Model):
    CATEGORY_CHOICES = [
        ('cerimonia', '💍 Cerimônia'),
        ('festa', '🎉 Festa'),
        ('making_of', '💄 Making Of'),
        ('pista', '🕺 Pista de Dança'),
        ('geral', '📸 Geral'),
    ]

    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name='categories')
    name = models.CharField(max_length=20, choices=CATEGORY_CHOICES)

    def __str__(self):
        return f"{self.event.name} - {self.get_name_display()}"
