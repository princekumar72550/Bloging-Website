from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import UserRegistrationForm, UserLoginForm, BlogPostForm
from .models import Category, Blogs

# -------------------------
# Home Page
# -------------------------
def home(request):
    posts = Blogs.objects.filter(status="published").order_by("-created_at")
    categories = Category.objects.all()
    featured_posts = posts.filter(is_featured=True)
    first_featured = featured_posts.first() if featured_posts.exists() else None

    context = {
        "posts": posts,
        "categories": categories,
        "first_featured": first_featured,
        "featured_posts": featured_posts,
    }
    return render(request, "blogs/home.html", context)

# -------------------------
# User Registration
# -------------------------
def register(request):
    if request.method == "POST":
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.is_staff = True
            user.save()
            messages.success(request, "Registration successful! You can now log in.")
            return redirect("blogs:login")
        else:
            messages.error(request, "Registration failed. Please fix the errors below.")
    else:
        form = UserRegistrationForm()
    return render(request, "blogs/register.html", {"form": form})

# -------------------------
# User Login
# -------------------------
def login_user(request):
    if request.method == "POST":
        form = UserLoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f"Welcome back, {user.username}!")
            return redirect("blogs:home")
        else:
            messages.error(request, "Invalid username or password.")
    else:
        form = UserLoginForm()
    return render(request, "blogs/login.html", {"form": form})

# -------------------------
# User Logout
# -------------------------
def logout_user(request):
    logout(request)
    messages.success(request, "You have been logged out.")
    return redirect("blogs:login")

# -------------------------
# User Dashboard
# -------------------------
@login_required
def user_dashboard(request, username):
    user_posts = Blogs.objects.filter(author=request.user).order_by("-created_at")
    return render(request, "blogs/user_dashboard.html", {
        "username": username,
        "posts": user_posts
    })

# -------------------------
# Create New Blog Post
# -------------------------
@login_required
def create_post(request, username):
    if request.user.username != username:
        messages.error(request, "You are not authorized to create posts for this user.")
        return redirect("blogs:home")

    if request.method == "POST":
        form = BlogPostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            messages.success(request, "Your blog post has been created!")
            return redirect("blogs:user_dashboard", username=request.user.username)
        else:
            messages.error(request, "Please correct the errors below.")
            print(form.errors)
    else:
        form = BlogPostForm()

    categories = Category.objects.all()  # Pass categories to template for dropdown
    return render(request, "blogs/create_post.html", {"form": form, "categories": categories})

# -------------------------
# Edit Blog Post
# -------------------------
@login_required
def edit_post(request, username, pk):
    post = get_object_or_404(Blogs, pk=pk, author=request.user)

    if request.user.username != username:
        messages.error(request, "You are not authorized to edit this post.")
        return redirect("blogs:home")

    if request.method == "POST":
        form = BlogPostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            form.save()
            messages.success(request, "Your blog post has been updated!")
            return redirect("blogs:user_dashboard", username=request.user.username)
        else:
            messages.error(request, "Please correct the errors below.")
            print(form.errors)
    else:
        form = BlogPostForm(instance=post)

    categories = Category.objects.all()
    return render(request, "blogs/edit_post.html", {"form": form, "post": post, "categories": categories})

# -------------------------
# Delete Blog Post
# -------------------------
@login_required
def delete_post(request, username, pk):
    post = get_object_or_404(Blogs, pk=pk, author=request.user)

    if request.user.username != username:
        messages.error(request, "You are not authorized to delete this post.")
        return redirect("blogs:home")

    if request.method == "POST":
        post.delete()
        messages.success(request, "Your blog post has been deleted!")
        return redirect("blogs:user_dashboard", username=request.user.username)

    return render(request, "blogs/delete_post.html", {"post": post})

# -------------------------
# Public Post Detail
# -------------------------
def post_detail(request, pk):
    post = get_object_or_404(Blogs, pk=pk, status="published")
    categories = Category.objects.all()
    related_posts = Blogs.objects.filter(category=post.category, status="published").exclude(id=pk)[:5]

    return render(request, "blogs/post_detail.html", {
        "post": post,
        "categories": categories,
        "related_posts": related_posts,
    })

# -------------------------
# Filter Posts by Category
# -------------------------
def posts_by_category(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    posts = Blogs.objects.filter(category=category, status="published")

    if not posts.exists():
        messages.info(request, "No posts found in this category.")

    context = {
        "posts": posts,
        "category": category,
    }
    return render(request, "blogs/posts_by_category.html", context)

# -------------------------
# Custom 404 Page
# -------------------------
def custom_404(request, exception):
    return render(request, "blogs/404.html", status=404)
