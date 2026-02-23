# 🚗 Linux Auto School — Django Web Sayt

Farg'ona shahridagi avtomaktab uchun zamonaviy veb-sayt. Ro'yxatdan o'tgan odamlarning ma'lumotlari avtomatik ravishda Telegram botga yuboriladi.

## 📋 Loyiha haqida

- **Django** web framework
- **Telegram Bot** integratsiyasi (LinuxAutoSchool_bot)
- **Premium dizayn** — qorong'u tema, animatsiyalar
- **Responsive** — mobil va desktop uchun moslashtirilgan
- **Admin panel** — barcha ro'yxatdan o'tganlarni ko'rish

## 🚀 O'rnatish

### 1. Loyihani yuklab oling va virtual muhit yarating

```bash
cd linuxautoschool
python -m venv venv
source venv/bin/activate  # Linux/Mac
# yoki
venv\Scripts\activate     # Windows
```

### 2. Kutubxonalarni o'rnating

```bash
pip install -r requirements.txt
```

### 3. Telegram bot sozlash

**A) Bot token olish:**
1. Telegram'da @BotFather ga yozing
2. `/newbot` buyrug'ini yuboring
3. Bot nomini kiriting: `LinuxAutoSchool_bot`
4. BotFather bergan **TOKEN**ni nusxalang

**B) Chat ID olish:**
1. Telegram botingizga `/start` yuboring
2. Brauzerda oching: `https://api.telegram.org/bot<TOKEN>/getUpdates`
3. JSON javobdan `chat.id` ni toping

**C) Tokenni sozlash (2 usul):**

**1-usul: Environment variable (tavsiya etiladi)**
```bash
export TELEGRAM_BOT_TOKEN="1234567890:AABBccDDeeFFggHH"
export TELEGRAM_CHAT_ID="123456789"
```

**2-usul: settings.py da to'g'ridan-to'g'ri yozish**
```python
# config/settings.py faylida:
TELEGRAM_BOT_TOKEN = '1234567890:AABBccDDeeFFggHH'
TELEGRAM_CHAT_ID = '123456789'
```

### 4. Ma'lumotlar bazasini yarating

```bash
python manage.py makemigrations
python manage.py migrate
```

### 5. Admin foydalanuvchi yarating

```bash
python manage.py createsuperuser
```

### 6. Serverni ishga tushiring

```bash
python manage.py runserver
```

## 🌐 Sahifalar

| URL | Sahifa |
|-----|--------|
| `/` | Bosh sahifa |
| `/register/` | Ro'yxatdan o'tish formasi |
| `/success/` | Muvaffaqiyat sahifasi |
| `/about/` | Biz haqimizda |
| `/contact/` | Aloqa |
| `/admin/` | Admin panel |

## 📱 Telegram Botga keladigan xabar namunasi

```
🚗 YANGI RO'YXATDAN O'TISH! 🚗
━━━━━━━━━━━━━━━━━━━━

👤 Ism: Alisher
👤 Familiya: Karimov
🎂 Yoshi: 22
📱 Telefon: +998 90 123 45 67

📚 Oldin o'qigan: 0 oy
🎯 Maqsadi: Shaxsiy ehtiyoj uchun
🕐 Bo'sh vaqti: Kechqurun (17:00 - 20:00)

💬 Qo'shimcha xabar:
Iloji boricha tezroq boshlashni xohlayman

━━━━━━━━━━━━━━━━━━━━
📅 Sana: 23.02.2026 14:30
🏫 Linux Auto School
```

## 📂 Loyiha tuzilishi

```
linuxautoschool/
├── config/
│   ├── settings.py          # Sozlamalar
│   ├── urls.py              # Asosiy URL'lar
│   └── wsgi.py
├── autoschool/
│   ├── models.py            # Registration modeli
│   ├── forms.py             # Ro'yxatdan o'tish formasi
│   ├── views.py             # Sahifa ko'rinishlari
│   ├── urls.py              # App URL'lari
│   ├── admin.py             # Admin panel
│   ├── telegram_service.py  # Telegram xabar yuborish
│   └── templates/autoschool/
│       ├── base.html        # Asosiy shablon
│       ├── home.html        # Bosh sahifa
│       ├── register.html    # Ro'yxatdan o'tish
│       ├── success.html     # Muvaffaqiyat
│       ├── about.html       # Biz haqimizda
│       └── contact.html     # Aloqa
├── manage.py
└── requirements.txt
```

## ⚙️ Sozlash

- Telefon raqamlarni `contact.html` va `base.html` da o'zgartiring
- Manzilni `contact.html` da to'ldiring
- Statistik raqamlarni `home.html` da o'zgartiring
- Logo va ranglarni `base.html` dagi CSS variables orqali o'zgartirish mumkin

---
**Linux Auto School** © 2025 | Farg'ona, O'zbekiston
