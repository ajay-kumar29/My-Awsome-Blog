
from django.urls import path
from blog import views


urlpatterns = [
    path('', views.blogPage, name = 'blog'),
    path('blogSearch/', views.blogSearch, name = 'blogSearch'),
    path('blogCreate/', views.blogCreate, name = 'blogCreate'),
    path('blogPosts/<int:blogId>', views.blogPosts, name = 'blogPosts'),
    path('blogComment', views.blogComment, name = 'blogComment'),
]