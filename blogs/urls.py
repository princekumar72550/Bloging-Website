from django.urls import path
from . import views

app_name = 'blogs'

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', views.login_user, name='login'),
    path('logout/', views.logout_user, name='logout'),
    path('dashboard/<str:username>/', views.user_dashboard, name='user_dashboard'),
    path('create/<str:username>/', views.create_post, name='create_post'),
    path('edit/<str:username>/<int:pk>/', views.edit_post, name='edit_post'),
    path('delete/<str:username>/<int:pk>/', views.delete_post, name='delete_post'),
    path('post/<int:pk>/', views.post_detail, name='post_detail'),
    path('category/<int:category_id>/', views.posts_by_category, name='posts_by_category'),
]