from django.contrib import admin
from .models import Registration


@admin.register(Registration)
class RegistrationAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'age', 'phone', 'purpose', 'free_time', 'telegram_sent', 'created_at')
    list_filter = ('purpose', 'free_time', 'telegram_sent', 'created_at')
    search_fields = ('first_name', 'last_name', 'phone')
    readonly_fields = ('created_at', 'telegram_sent')
    ordering = ('-created_at',)
