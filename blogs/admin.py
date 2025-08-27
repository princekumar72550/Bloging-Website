from django.contrib import admin
from .models import Category, Blogs

# -------------------------
# Category Admin
# -------------------------
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('category_name', 'created_at', 'updated_at')
    search_fields = ('category_name',)

    # Optional: limit categories per user if you add 'created_by' field
    # def get_queryset(self, request):
    #     qs = super().get_queryset(request)
    #     if request.user.is_superuser:
    #         return qs
    #     return qs.filter(created_by=request.user)
    
    # def save_model(self, request, obj, form, change):
    #     if not obj.pk:
    #         obj.created_by = request.user
    #     super().save_model(request, obj, form, change)

# -------------------------
# Blogs Admin
# -------------------------
class BlogsAdmin(admin.ModelAdmin):
    list_display = (
        'id', 'title', 'slug', 'author', 'category',
        'status', 'created_at', 'updated_at', 'is_featured'
    )
    search_fields = ('title', 'slug', 'author__username', 'category__category_name')
    list_filter = ('status', 'category', 'created_at')
    prepopulated_fields = {'slug': ('title',)}
    ordering = ('-created_at',)
    list_editable = ('status', 'is_featured')

    # 🔹 Users see only their own posts
    def get_queryset(self, request):
        qs = super().get_queryset(request)
        if request.user.is_superuser:
            return qs
        return qs.filter(author=request.user)

    # 🔹 Users can edit only their own posts
    def has_change_permission(self, request, obj=None):
        has_permission = super().has_change_permission(request, obj)
        if not has_permission:
            return False
        if obj and not request.user.is_superuser and obj.author != request.user:
            return False
        return True

    # 🔹 Users can delete only their own posts
    def has_delete_permission(self, request, obj=None):
        if obj and not request.user.is_superuser and obj.author != request.user:
            return False
        return super().has_delete_permission(request, obj)

    # 🔹 Users cannot edit 'is_featured'
    def get_readonly_fields(self, request, obj=None):
        if not request.user.is_superuser:
            return ('is_featured',)
        return super().get_readonly_fields(request, obj)

    # 🔹 Auto-assign logged-in user as author when adding a post
    def save_model(self, request, obj, form, change):
        if not change or not obj.author:
            obj.author = request.user
        obj.save()

# -------------------------
# Register models
# -------------------------
admin.site.register(Category, CategoryAdmin)
admin.site.register(Blogs, BlogsAdmin)
