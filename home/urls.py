
from django.urls import path,include
from home import views

urlpatterns = [
path('', views.home, name ='home'),
path('about/', views.about, name ="about"),
path('contact/', views.contact , name = "contact"),
path('signup/', views.handleSignup , name = "signup"),
path('login/', views.handleLogin, name = "login"),
path('logout/', views.handleLogout, name = "logout"),
]