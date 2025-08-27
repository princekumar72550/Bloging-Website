from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from .models import Profile


# -------------------------
# User Registration Form
# -------------------------
class RegisterForm(UserCreationForm):
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(
            attrs={
                "placeholder": "Email Address",
                "class": "form-control"
            }
        )
    )

    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2"]

        widgets = {
            "username": forms.TextInput(attrs={
                "placeholder": "Username",
                "class": "form-control"
            }),
            "password1": forms.PasswordInput(attrs={
                "placeholder": "Password",
                "class": "form-control"
            }),
            "password2": forms.PasswordInput(attrs={
                "placeholder": "Confirm Password",
                "class": "form-control"
            }),
        }

    def clean_email(self):
        email = self.cleaned_data.get("email")
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError("This email address is already registered.")
        return email


# -------------------------
# User Login Form
# -------------------------
class LoginForm(AuthenticationForm):
    username = forms.CharField(
        max_length=150,
        required=True,
        widget=forms.TextInput(
            attrs={
                "placeholder": "Username",
                "class": "form-control"
            }
        )
    )
    password = forms.CharField(
        required=True,
        widget=forms.PasswordInput(
            attrs={
                "placeholder": "Password",
                "class": "form-control"
            }
        )
    )


# -------------------------
# User Profile Form
# -------------------------
class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ["bio", "profile_pic"]

        widgets = {
            "bio": forms.Textarea(attrs={
                "placeholder": "Tell us about yourself...",
                "class": "form-control",
                "rows": 3
            }),
            "profile_pic": forms.ClearableFileInput(attrs={
                "class": "form-control"
            }),
        }
