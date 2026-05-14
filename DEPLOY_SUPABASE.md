# 🚀 Deploy no Supabase + casamentodouglaseamanda.site

## PASSO 1 — Supabase (banco PostgreSQL grátis)

1. Acesse **supabase.com** → "Start your project" → crie conta
2. Clique **"New Project"**
   - Name: `memorias`
   - Database Password: anote uma senha forte
   - Region: **South America (São Paulo)**
3. Aguarde ~2 min até criar
4. Vá em **Settings → Database → Connection String → URI**
   - Copie a string que começa com `postgresql://postgres:...`

---

## PASSO 2 — Atualizar settings.py

Abra `memorias_project/settings.py` e substitua o bloco DATABASES:

```python
import dj_database_url

DATABASES = {
    'default': dj_database_url.parse(
        'postgresql://postgres:[SUA-SENHA]@db.[SEU-ID].supabase.co:5432/postgres',
        conn_max_age=600
    )
}
```

Instale o pacote:
```powershell
pip install dj-database-url
```

---

## PASSO 3 — Rodar migrations no Supabase

```powershell
python manage.py migrate
python manage.py createsuperuser
```

Recriar o evento de demonstração:
```powershell
python manage.py shell
```
```python
from django.contrib.auth.models import User
from apps.events.models import Event, Plan
from django.utils import timezone
from datetime import timedelta

user = User.objects.first()
Plan.objects.get_or_create(user=user, defaults={'plan_type': 'premium'})
Event.objects.create(
    owner=user,
    name="Amanda & Douglas",
    slug="amanda-douglas",
    event_type="casamento",
    date=timezone.now() + timedelta(days=30),
    venue="Espaço Villa Nova, Brasília",
    status="ativo",
    custom_message="Queridos amigos, compartilhem os momentos mais especiais desta noite! 💛",
    cover_image_url="https://images.unsplash.com/photo-1519741497674-611481863552?w=1200",
)
exit()
```

---

## PASSO 4 — Deploy no Railway (para usar o domínio)

1. Acesse **railway.app** → crie conta com GitHub
2. **"New Project" → "Deploy from GitHub repo"**
   - Faça upload do projeto ou use GitHub Desktop
3. Adicione as variáveis de ambiente no Railway:

```
SECRET_KEY=django-insecure-mude-isso-para-producao-use-secrets
DEBUG=False
ALLOWED_HOSTS=casamentodouglaseamanda.site,www.casamentodouglaseamanda.site
DATABASE_URL=postgresql://postgres:[SENHA]@db.[ID].supabase.co:5432/postgres
CLOUDINARY_CLOUD_NAME=seu-cloud-name
CLOUDINARY_API_KEY=sua-key
CLOUDINARY_API_SECRET=seu-secret
```

4. Adicione um **Procfile** na raiz do projeto:
```
web: gunicorn memorias_project.wsgi --workers 2
```

5. Após deploy, vá em **Settings → Networking → Custom Domain**
   - Adicione: `casamentodouglaseamanda.site`
   - Railway vai te dar um CNAME para apontar no seu registrador

---

## PASSO 5 — Apontar o domínio

No painel onde comprou o domínio:
- Adicione um registro **CNAME**:
  - Nome: `@` (ou `www`)
  - Valor: o CNAME fornecido pelo Railway

---

## ALTERNATIVA MAIS SIMPLES — Render.com

1. **render.com** → New → Web Service → conecte o repo
2. Adicione as mesmas variáveis de ambiente
3. Em **Settings → Custom Domains** → adicione `casamentodouglaseamanda.site`

---

## 💡 IDEIA DE NEGÓCIO

### Memórias — SaaS de Fotos para Eventos Brasileiros

**Proposta de valor:**
Você viveu o problema na pele (Amanda & Douglas é real!).
Isso é o melhor início para um SaaS.

**Modelo de receita:**
- R$ 97 por evento (básico) — mercado: ~2,8M casamentos/ano no Brasil
- R$ 197 premium — fotógrafos e assessores compram vários
- R$ 397 luxo — cerimonialistas compram plano anual

**Go-to-market:**
1. Use o evento real como portfólio/case
2. Ofereça grátis para 5 fotógrafos parceiros em troca de indicação
3. Grupos de assessores de casamento no WhatsApp/Instagram
4. TikTok mostrando a experiência dos convidados enviando fotos

**Diferenciais vs WedUploader (gringo):**
- Preço em Real, suporte em PT-BR
- PIX nativo
- Integração com WhatsApp
- Slideshow para TV (diferencial forte no mercado BR)
- Domínio personalizado casamentodouglaseamanda.site como prova

**Próximas features que vendem:**
- Impressão de fotos via API (Photobook BR)
- Notificação WhatsApp quando alguém envia foto
- Álbum digital compartilhável pós-evento
- IA para selecionar as 10 melhores fotos automaticamente

**Meta realista:**
- 10 clientes no mês 1 = R$ 970–1.970
- 50 clientes no mês 3 = R$ ~7.000/mês
- 200 clientes no mês 6 = R$ ~25.000/mês (produto vive sozinho)
