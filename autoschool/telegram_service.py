"""
Telegram bot orqali xabar yuborish servisi.
LinuxAutoSchool_bot ga yangi ro'yxatdan o'tgan odamlar haqida xabar yuboradi.
"""
import requests
import logging
from django.conf import settings

logger = logging.getLogger(__name__)


def send_telegram_message(registration):
    """
    Yangi ro'yxatdan o'tgan odam ma'lumotlarini Telegram botga yuboradi.
    """
    bot_token = settings.TELEGRAM_BOT_TOKEN
    chat_id = settings.TELEGRAM_CHAT_ID

    if bot_token == 'YOUR_BOT_TOKEN_HERE' or chat_id == 'YOUR_CHAT_ID_HERE':
        logger.warning("Telegram bot token yoki chat ID sozlanmagan!")
        return False

    # Chiroyli formatda xabar tayyorlash
    purpose_display = dict(registration.PURPOSE_CHOICES).get(
        registration.purpose, registration.purpose
    )
    free_time_display = dict(registration.TIME_CHOICES).get(
        registration.free_time, registration.free_time
    )

    message = f"""
🚗 <b>YANGI RO'YXATDAN O'TISH!</b> 🚗
━━━━━━━━━━━━━━━━━━━━

👤 <b>Ism:</b> {registration.first_name}
👤 <b>Familiya:</b> {registration.last_name}
🎂 <b>Yoshi:</b> {registration.age}
📱 <b>Telefon:</b> {registration.phone}

📚 <b>Oldin o'qigan:</b> {registration.previous_months} oy
🎯 <b>Maqsadi:</b> {purpose_display}
🕐 <b>Bo'sh vaqti:</b> {free_time_display}

💬 <b>Qo'shimcha xabar:</b>
{registration.message or "Yo'q"}

━━━━━━━━━━━━━━━━━━━━
📅 <b>Sana:</b> {registration.created_at.strftime('%d.%m.%Y %H:%M')}
🏫 <b>Linux Auto School</b>
"""

    url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
    payload = {
        'chat_id': chat_id,
        'text': message.strip(),
        'parse_mode': 'HTML',
    }

    try:
        response = requests.post(url, data=payload, timeout=10)
        if response.status_code == 200:
            logger.info(f"Telegram xabar yuborildi: {registration}")
            return True
        else:
            logger.error(f"Telegram xato: {response.status_code} - {response.text}")
            return False
    except requests.exceptions.RequestException as e:
        logger.error(f"Telegram ulanish xatosi: {e}")
        return False
