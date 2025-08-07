from django.contrib import admin
from .models import Category, Blogs

class CategoryAdmin(admin.ModelAdmin):
    list_display = ('category_name', 'created_at', 'updated_at')
    search_fields = ('category_name',)

class BlogsAdmin(admin.ModelAdmin):
    list_display = ('title', 'slug', 'author', 'category', 'status', 'created_at', 'updated_at', 'is_featured')  # ✅ fixed
    search_fields = ('title', 'slug', 'author__username', 'category__category_name')
    list_filter = ('status', 'category', 'created_at')
    prepopulated_fields = {'slug': ('title',)}
    ordering = ('-created_at',)
    list_editable = ('status', 'is_featured')  # ✅ fixed

admin.site.register(Category, CategoryAdmin)
admin.site.register(Blogs, BlogsAdmin)
