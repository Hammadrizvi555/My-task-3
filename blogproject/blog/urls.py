from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),
    path('posts/', views.get_posts),
    path('posts/<int:id>/', views.get_post),
    path('posts/create/', views.create_post),
    path('posts/delete/<int:id>/', views.delete_post),
]
