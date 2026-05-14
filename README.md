# 📸 Memórias — Plataforma SaaS de Fotos para Eventos

Plataforma premium para compartilhamento de fotos e vídeos em casamentos,
aniversários, formaturas e eventos via QR Code.

---

## 🚀 Setup Rápido

### 1. Clonar e configurar ambiente

```bash
cd memorias
python -m venv venv
source venv/bin/activate        # Linux/Mac
# venv\Scripts\activate         # Windows
pip install -r requirements.txt
```

### 2. Variáveis de ambiente

```bash
cp .env.example .env
# Edite .env com suas credenciais
```

Você precisa de:
- **PostgreSQL** rodando localmente (ou Railway/Render em produção)
- **Cloudinary** — conta gratuita em cloudinary.com

### 3. Banco de dados

```bash
python manage.py migrate
python manage.py createsuperuser
```

### 4. Criar evento de demonstração

```bash
python manage.py shell
```

```python
from django.contrib.auth.models import User
from apps.events.models import Event
from datetime import datetime, timezone

user = User.objects.first()

event = Event.objects.create(
    owner=user,
    name="Amanda & Douglas",
    slug="amanda-douglas",
    event_type="casamento",
    date=datetime(2025, 8, 15, 18, 0, tzinfo=timezone.utc),
    venue="Espaço Villa Nova, São Paulo",
    status="ativo",
    custom_message="Queridos amigos, compartilhem os momentos mais especiais desta noite! 💛",
    cover_image_url="https://images.unsplash.com/photo-1519741497674-611481863552?w=1200",
)
print(f"Evento criado: /e/{event.slug}/")
```

### 5. Executar

```bash
python manage.py runserver
```

Acesse:
- **Landing Page**: http://localhost:8000/
- **Evento**: http://localhost:8000/e/amanda-douglas/
- **Upload**: http://localhost:8000/upload/amanda-douglas/
- **Galeria**: http://localhost:8000/galeria/amanda-douglas/
- **Dashboard**: http://localhost:8000/dashboard/
- **Admin Django**: http://localhost:8000/admin/

---

## 🏗️ Estrutura do Projeto

```
memorias/
├── memorias_project/       # Configurações Django
│   ├── settings.py
│   └── urls.py
├── apps/
│   ├── events/             # Modelo de eventos, landing page, QR Code
│   ├── uploads/            # Upload Cloudinary, modelo Media
│   ├── gallery/            # Galeria real-time, slideshow
│   ├── dashboard/          # Painel admin, gestão de mídia
│   └── accounts/           # Autenticação, registro
├── templates/
│   ├── base/               # Template base com design system
│   ├── events/             # Landing page + página do evento
│   ├── uploads/            # Tela de upload mobile-first
│   ├── gallery/            # Galeria estilo Pinterest + Slideshow TV
│   ├── dashboard/          # Dashboard elegante
│   └── accounts/           # Login / Cadastro
├── static/                 # CSS, JS, imagens
└── requirements.txt
```

---

## 🌐 Deploy (Railway)

```bash
# Adicione variáveis de ambiente no painel Railway
# e conecte ao repositório GitHub

railway login
railway init
railway up
```

Variáveis necessárias no Railway:
```
SECRET_KEY=...
DEBUG=False
DATABASE_URL=postgresql://... (gerado automaticamente)
CLOUDINARY_CLOUD_NAME=...
CLOUDINARY_API_KEY=...
CLOUDINARY_API_SECRET=...
ALLOWED_HOSTS=seu-app.railway.app
```

---

## 📦 Planos SaaS

| Plano | Eventos | Fotos | Armazenamento | Preço |
|-------|---------|-------|---------------|-------|
| Básico | 1 | 200 | 5GB | R$ 97 |
| Premium | 3 | 1.000 | 20GB | R$ 197 |
| Luxo | 10 | 5.000 | 100GB | R$ 397 |

---

## ✨ Funcionalidades

- **QR Code dinâmico** gerado automaticamente por evento
- **Upload sem login** — qualquer convidado envia fotos direto pelo celular
- **Galeria em tempo real** com polling automático (novas fotos aparecem ao vivo)
- **Slideshow para TV** — tela cheia, autoplay, ideal para projeção no evento
- **Moderação de conteúdo** — aprove/rejeite fotos antes de publicar
- **Download em alta resolução** — fotos originais preservadas no Cloudinary
- **Categorias** — Cerimônia, Festa, Making Of, Pista de Dança
- **Curtidas** por sessão (sem login)
- **Dashboard admin** completo com métricas

---

## 🎨 Design

- **Paleta**: Branco creme · Dourado champagne (#C9A96E) · Preto obsidiana
- **Tipografia**: Cormorant Garamond (serif elegante) + Jost (sans moderno)
- **Mobile-first**: Todas as páginas otimizadas para celular
- **Animações**: Transições suaves, fadeInUp, countdown ao vivo

---

## 🔮 Roadmap Futuro

- [ ] Integração PIX (Pagar.me / Gerencianet)
- [ ] Integração Stripe (pagamentos internacionais)
- [ ] Domínio personalizado por evento
- [ ] IA para selecionar melhores momentos (faces, sorrisos)
- [ ] Álbum impresso automático via API gráfica
- [ ] App React Native (iOS/Android)
- [ ] Notificações WhatsApp para o casal
