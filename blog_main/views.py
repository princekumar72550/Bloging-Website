from django.shortcuts import render
from blogs.models import Category, Blogs

def home(request):
    categories = Category.objects.all()
    featured_posts = Blogs.objects.filter(is_featured=True, status='published')
    first_featured = featured_posts.first()
    posts = Blogs.objects.filter(status='published')

    context = {
        'categories': categories,
        'first_featured': first_featured,
        'featured_posts': featured_posts,
        'posts': posts,
    }
    return render(request, 'blogs/home.html', context)  # fixed path

def login_view(request):
    return render(request, 'users/login.html')  # fixed path

def register(request):
    return render(request, 'users/register.html')  # fixed path
