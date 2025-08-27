from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib import messages
from .forms import RegisterForm, LoginForm, ProfileForm
from .models import Profile


# -------------------------
# Register
# -------------------------
def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, 'Registration successful. Please login.')
            return redirect('users:login')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = RegisterForm()

    return render(request, 'users/register.html', {'form': form})


# -------------------------
# Login
# -------------------------
def login_user(request):
    if request.user.is_authenticated:
        return redirect('blogs:home')  # ✅ better than "/"

    if request.method == 'POST':
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            login(request, form.get_user())
            messages.success(request, 'Login successful.')
            next_url = request.GET.get('next', 'blogs:home')
            return redirect(next_url)
        else:
            messages.error(request, 'Invalid username or password.')
    else:
        form = LoginForm(request)

    return render(request, 'users/login.html', {'form': form})


# -------------------------
# Logout
# -------------------------
@login_required
def logout_user(request):
    logout(request)
    messages.success(request, 'You have been logged out.')
    return redirect('users:login')


# -------------------------
# Profile Page
# -------------------------
@login_required
def profile(request, username):
    profile_user = get_object_or_404(User, username=username)
    profile, created = Profile.objects.get_or_create(user=profile_user)  # ✅ safe fetch/create

    return render(request, 'users/profile.html', {
        'profile_user': profile_user,
        'profile': profile
    })


# -------------------------
# Edit Profile
# -------------------------
@login_required
def edit_profile(request, username):
    profile_user = get_object_or_404(User, username=username)
    profile, created = Profile.objects.get_or_create(user=profile_user)

    if request.user != profile_user:
        messages.error(request, "You cannot edit someone else's profile.")
        return redirect('users:profile', username=username)

    if request.method == "POST":
        form = ProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, "Your profile has been updated successfully.")
            return redirect('users:profile', username=username)
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = ProfileForm(instance=profile)

    return render(request, 'users/edit_profile.html', {
        'form': form,
        'profile_user': profile_user
    })
