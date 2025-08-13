from django.db import models
from django.contrib.auth.models import User

# Blog category model
class Category(models.Model):
    category_name = models.CharField(max_length=100, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = 'Categories'

    def __str__(self):
        return self.category_name


# Blog status choices
STATUS_CHOICES = (
    ('draft', 'Draft'),
    ('published', 'Published'),
)

# Blog model
class Blogs(models.Model):
    title = models.CharField(max_length=200, unique=True)
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    content = models.TextField()
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='blogs')
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='blogs')
    blog_image = models.ImageField(upload_to='uploads/%y/%m/%d', blank=True, null=True)
    short_description = models.CharField(max_length=1000, blank=True, null=True)
    blog_body = models.TextField(max_length=3000, blank=True, null=True)
    status = models.CharField(max_length=100, choices=STATUS_CHOICES, default='draft')
    is_featured = models.BooleanField(default=False) 
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.category.category_name} - {self.title}"

    class Meta:
        verbose_name_plural = 'Blogs'
    
    def __str__(self):
        return self.title
