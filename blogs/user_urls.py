from django.urls import path
from . import views

app_name = "blogs_user"

urlpatterns = [
    path("", views.user_dashboard, name="user_dashboard"),
    path("create/", views.create_post, name="create_post"),
    path("edit/<int:pk>/", views.edit_post, name="edit_post"),
    path("delete/<int:pk>/", views.delete_post, name="delete_post"),
]
