from django.db import models


class Registration(models.Model):
    """Avtomaktabga ro'yxatdan o'tish modeli"""

    PURPOSE_CHOICES = [
        ('shaxsiy', 'Shaxsiy ehtiyoj uchun'),
        ('ish', 'Ish uchun kerak'),
        ('oilaviy', 'Oilaviy ehtiyoj'),
        ('biznes', 'Biznes/Tadbirkorlik uchun'),
        ('boshqa', 'Boshqa sabab'),
    ]

    TIME_CHOICES = [
        ('ertalab', 'Ertalab (08:00 - 12:00)'),
        ('tushdan_keyin', 'Tushdan keyin (13:00 - 17:00)'),
        ('kechqurun', 'Kechqurun (17:00 - 20:00)'),
        ('dam_olish', 'Dam olish kunlari'),
        ('ixtiyoriy', 'Ixtiyoriy vaqtda'),
    ]

    first_name = models.CharField(max_length=100, verbose_name="Ism")
    last_name = models.CharField(max_length=100, verbose_name="Familiya")
    age = models.PositiveIntegerField(verbose_name="Yosh")
    phone = models.CharField(max_length=20, verbose_name="Telefon raqam")
    previous_months = models.PositiveIntegerField(
        default=0,
        verbose_name="Oldin necha oy o'qigan"
    )
    purpose = models.CharField(
        max_length=20,
        choices=PURPOSE_CHOICES,
        verbose_name="Prava olish maqsadi"
    )
    free_time = models.CharField(
        max_length=20,
        choices=TIME_CHOICES,
        verbose_name="Bo'sh vaqti"
    )
    message = models.TextField(
        blank=True,
        null=True,
        verbose_name="Qo'shimcha xabar"
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Ro'yxatdan o'tgan vaqt")
    telegram_sent = models.BooleanField(default=False, verbose_name="Telegramga yuborildi")

    class Meta:
        verbose_name = "Ro'yxatdan o'tgan"
        verbose_name_plural = "Ro'yxatdan o'tganlar"
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.first_name} {self.last_name} - {self.created_at.strftime('%d.%m.%Y')}"
