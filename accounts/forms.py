from django import forms
from .models import User


class RegisterForm(forms.ModelForm):

    password = forms.CharField(widget=forms.PasswordInput)

    class Meta:

        model = User

        fields = ['first_name','email','password','age','city','phone']