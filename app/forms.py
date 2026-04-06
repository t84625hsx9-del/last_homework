from .models import User
from django.views.generic import CreateView, UpdateView, DetailView
from django.contrib.auth.forms import UserCreationForm
from django.core.exceptions import ValidationError
from django import forms

class MyUserCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model=User
        fields=('username', 'email', 'phone', 'surname')

    def clean_phone_number(self):
        phone_number=self.cleaned_data.get('phone')
        if not phone_number.startswith('+') or not phone_number[1:].isdigit():
            raise ValidationError('Надо писать номер начиная со знака + и писать после + только числа!!')
        if len(phone_number)<11:
            raise ValidationError('Пишите номер нормально >:(')
        
        return phone_number


class MyUserUpdateForm(forms.ModelForm):
    class Meta(UserCreationForm.Meta):
        model=User
        fields=('username', 'email', 'phone', 'surname')

    def clean_phone_number(self):
        phone_number=self.cleaned_data.get('phone')
        if not phone_number.startswith('+') or not phone_number[1:].isdigit():
            raise ValidationError('Надо писать номер начиная со знака + и писать после + только числа!!')
        if len(phone_number)<11:
            raise ValidationError('Пишите номер нормально >:(')
        
        return phone_number

        
             
        
        

