from django.shortcuts import render, redirect, get_object_or_404, HttpResponse
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from .forms import UserRegistrationForm, UserLoginForm
from .models import Category, Blogs

# -------------------------
# Home Page
# -------------------------
def home(request):
    posts = Blogs.objects.filter(status='published').order_by('-created_at')
    categories = Category.objects.all()
    featured_posts = posts.filter(is_featured=True)
    first_featured = featured_posts.first() if featured_posts.exists() else None

    context = {
        'posts': posts,
        'categories': categories,
        'first_featured': first_featured,
        'featured_posts': featured_posts,
    }
    return render(request, 'home.html', context)

# -------------------------
# User Registration
# -------------------------
def register(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)  # Don't save yet
            user.set_password(form.cleaned_data['password1'])  # Hash password
            user.save()  # Save user first

            # Save many-to-many fields (groups & permissions)
            form.save_m2m()

            messages.success(request, 'Registration successful! You can now log in.')
            return redirect('login')
        else:
            messages.error(request, "Registration failed. Please correct the errors below.")
    else:
        form = UserRegistrationForm()

    return render(request, 'registration/register.html', {'form': form})

# -------------------------
# User Login
# -------------------------
def login_user(request):
    if request.method == 'POST':
        form = UserLoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']

            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, 'Login successful.')
                return redirect('home')
            else:
                messages.error(request, 'Invalid username or password.')
    else:
        form = UserLoginForm()

    return render(request, 'registration/login.html', {'form': form})

# -------------------------
# User Logout
# -------------------------
def logout_user(request):
    logout(request)
    messages.success(request, 'You have been logged out.')
    return redirect('login')

# -------------------------
# Filter Posts by Category
# -------------------------
def posts_by_category(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    posts = Blogs.objects.filter(category=category, status='published')
    if not posts:
        messages.info(request, 'No posts found in this category.')
    context = {
        'posts': posts,
        'category': category,
    }
    return render(request, 'posts_by_category.html', context)

# -------------------------
# Custom 404 Page
# -------------------------
def custom_404(request, exception):
    return render(request, '404.html', status=404)
