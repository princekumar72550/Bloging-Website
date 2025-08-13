from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.login_user, name='login'),
    path('register/', views.register, name='register'),
    path('<int:category_id>/', views.posts_by_category, name='posts_by_category'),
]
