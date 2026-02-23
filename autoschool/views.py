from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import RegistrationForm
from .telegram_service import send_telegram_message


def home(request):
    """Bosh sahifa"""
    return render(request, 'autoschool/home.html')


def register(request):
    """Ro'yxatdan o'tish sahifasi"""
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            registration = form.save()

            # Telegram botga xabar yuborish
            sent = send_telegram_message(registration)
            if sent:
                registration.telegram_sent = True
                registration.save()

            messages.success(
                request,
                "✅ Ro'yxatdan muvaffaqiyatli o'tdingiz! Tez orada siz bilan bog'lanamiz."
            )
            return redirect('success')
    else:
        form = RegistrationForm()

    return render(request, 'autoschool/register.html', {'form': form})


def success(request):
    """Muvaffaqiyatli ro'yxatdan o'tish sahifasi"""
    return render(request, 'autoschool/success.html')


def about(request):
    """Biz haqimizda sahifasi"""
    return render(request, 'autoschool/about.html')


def contact(request):
    """Aloqa sahifasi"""
    return render(request, 'autoschool/contact.html')
