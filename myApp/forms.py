
from django import forms
from django.contrib.auth.models import User
from .models import Movie


class SignupForm(forms.ModelForm):

    password = forms.CharField(
        widget=forms.PasswordInput(),
        label="Password"
    )

    class Meta:
        model = User
        fields = [
            'username',
            'first_name',
            'last_name',
            'email',
            'password'
        ]


class BookingForm(forms.Form):

    name = forms.CharField(
        max_length=100,
        label="Name"
    )

    number_of_ticket = forms.IntegerField(
        label="Specify Number of Tickets",
        min_value=1
    )
