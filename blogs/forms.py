from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User, Group, Permission
from .models import Blogs
from django.contrib.auth import authenticate
from django.contrib.auth.models import User

# -------------------------
# Blog Form
# -------------------------
class BlogForm(forms.ModelForm):
    class Meta:
        model = Blogs
        fields = ['title', 'slug', 'author', 'category', 'content', 'status', 'is_featured']
        widgets = {
            'content': forms.Textarea(attrs={'rows': 5, 'cols': 20}),
        }

# -------------------------
# User Registration Form
# -------------------------
class UserRegistrationForm(UserCreationForm):
    first_name = forms.CharField(max_length=30, required=False, label='First name')
    last_name = forms.CharField(max_length=30, required=False, label='Last name')
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={'placeholder': 'Enter your email'}))
    is_active = forms.BooleanField(initial=True, required=False, label='Active')


    class Meta:
        model = User
        fields = [
            'username',
            'first_name',
            'last_name',
            'email',
            'password1',
            'password2',
            'is_active',
        ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # Remove default help texts
        for fieldname in ['username', 'password1', 'password2']:
            self.fields[fieldname].help_text = ''

        # Add placeholders
        self.fields['first_name'].widget.attrs['placeholder'] = 'Enter first name'
        self.fields['last_name'].widget.attrs['placeholder'] = 'Enter last name'
        self.fields['email'].widget.attrs['placeholder'] = 'Enter your email'
        self.fields['username'].widget.attrs['placeholder'] = 'Choose a username'
        self.fields['password1'].widget.attrs['placeholder'] = 'Enter password'
        self.fields['password2'].widget.attrs['placeholder'] = 'Confirm password'

# -------------------------
# User Login Form
# -------------------------
class UserLoginForm(forms.Form):
    identifier = forms.CharField(
        max_length=150,
        widget=forms.TextInput(attrs={'placeholder': 'Username or Email'}),
        label='Username or Email'
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={'placeholder': 'Password'})
    )

    def clean(self):
        cleaned_data = super().clean()
        identifier = cleaned_data.get('identifier')
        password = cleaned_data.get('password')

        if identifier and password:
            user = None

            # Try to get user by username
            user = authenticate(username=identifier, password=password)
            if not user:
                # Try to get user by email
                try:
                    user_obj = User.objects.get(email__iexact=identifier)
                    user = authenticate(username=user_obj.username, password=password)
                except User.DoesNotExist:
                    pass

            if not user:
                raise forms.ValidationError("Invalid username/email or password")
            self.user = user

        return cleaned_data
