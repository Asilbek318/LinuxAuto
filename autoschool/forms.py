from django import forms
from .models import Registration


class RegistrationForm(forms.ModelForm):
    class Meta:
        model = Registration
        fields = [
            'first_name', 'last_name', 'age', 'phone',
            'previous_months', 'purpose', 'free_time', 'message'
        ]
        widgets = {
            'first_name': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Ismingizni kiriting',
            }),
            'last_name': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Familiyangizni kiriting',
            }),
            'age': forms.NumberInput(attrs={
                'class': 'form-input',
                'placeholder': 'Yoshingiz',
                'min': 16,
                'max': 65,
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': '+998 90 123 45 67',
            }),
            'previous_months': forms.NumberInput(attrs={
                'class': 'form-input',
                'placeholder': '0',
                'min': 0,
            }),
            'purpose': forms.Select(attrs={
                'class': 'form-input',
            }),
            'free_time': forms.Select(attrs={
                'class': 'form-input',
            }),
            'message': forms.Textarea(attrs={
                'class': 'form-input',
                'placeholder': "Qo'shimcha ma'lumot yoki savolingiz bo'lsa yozing...",
                'rows': 3,
            }),
        }
        labels = {
            'first_name': 'Ismingiz',
            'last_name': 'Familiyangiz',
            'age': 'Yoshingiz',
            'phone': 'Telefon raqam',
            'previous_months': "Oldin necha oy o'qigansiz?",
            'purpose': 'Prava olish maqsadingiz',
            'free_time': "Bo'sh vaqtingiz",
            'message': "Qo'shimcha xabar",
        }
