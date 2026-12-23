
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError


class CustomUserCreationForm(UserCreationForm):

    class Meta:
        model = get_user_model()
        fields = ('username',)

    def clean_username(self):
        username = self.cleaned_data.get('username')

        User = get_user_model()

        if User.objects.filter(username__iexact=username).exists():
            raise ValidationError(
                "This username is already taken. Please choose another one."
            )

        return username


from django import forms


class EditProfileForm(forms.ModelForm):

    class Meta:
        model = get_user_model()

        fields = [
            'username',
            'first_name',
            'last_name',
            'email',
        ]

        widgets = {
            'username': forms.TextInput(attrs={
                'placeholder': 'Enter your username'
            }),
            'first_name': forms.TextInput(attrs={
                'placeholder': 'Enter your first name'
            }),
            'last_name': forms.TextInput(attrs={
                'placeholder': 'Enter your last name'
            }),
            'email': forms.EmailInput(attrs={
                'placeholder': 'Enter your email address'
            }),
        }

class ProfilePictureForm(forms.ModelForm):

    class Meta:
        model = get_user_model()
        fields = ['profile_picture']