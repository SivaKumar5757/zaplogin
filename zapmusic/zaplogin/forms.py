from django import forms
from .models import Zapmusic_user
class UserLoginForm(forms.Form):
    email = forms.CharField(
        max_length=150,
        min_length=5,
        widget=forms.TextInput(attrs={
            'placeholder': 'Enter your email',
            'autocomplete':"off", 
                'autocorrect':"off", 
                'autocapitalize':"off" ,
                'spellcheck':"false",
        })
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'placeholder': 'Enter your password',
            'autocomplete':"off", 
                'autocorrect':"off", 
                'autocapitalize':"off" ,
                'spellcheck':"false",
        }),
        min_length=8,
        max_length=50
    )


class UserSignupForm(forms.ModelForm):
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'placeholder': 'Create a password',
            'autocomplete':"off", 
                'autocorrect':"off", 
                'autocapitalize':"off" ,
                'spellcheck':"false",
        }),
        min_length=8,
        max_length=50,
        help_text="Password must be between 8 and 50 characters."
    )
    confirm_password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'placeholder': 'Confirm your password',
            'autocomplete':"off", 
                'autocorrect':"off", 
                'autocapitalize':"off" ,
                'spellcheck':"false",
        }),
        min_length=8,
        max_length=50
    )
    class Meta:
        model = Zapmusic_user
        fields = ['email', 'name', 'password', 'confirm_password']

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")

        if password != confirm_password:
            raise forms.ValidationError("Passwords do not match.")
        if Zapmusic_user.objects.filter(email=cleaned_data.get('email')).exists():
            raise forms.ValidationError("User with this email already exists.")
        return cleaned_data


class StepEmailForm(forms.Form):
    email = forms.EmailField(
        label="Email",
        max_length=150,
        min_length=5,
        widget=forms.EmailInput(attrs={
            'placeholder': 'Enter your email',
            'autocomplete':"off", 
                'autocorrect':"off", 
                'autocapitalize':"off" ,
                'spellcheck':"false",
        })
    )


class StepUsernameNameForm(forms.Form):
    name = forms.CharField(
        label="Full Name",
        max_length=30,
        min_length=4,
        widget=forms.TextInput(attrs={'placeholder': 'Enter your full name',
                    'autocomplete':"off", 
                'autocorrect':"off", 
                'autocapitalize':"off" ,
                'spellcheck':"false",}),
        
    )

