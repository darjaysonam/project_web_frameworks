from django.contrib import admin
from django.urls import path, include
from .import views
from django.urls import path

urlpatterns = [
    path('', views.home, name="home"),
    path('signup/', views.signup, name="signup"),
    path('signin/', views.signin, name="signin"),
    path('signout/', views.signout, name="signout"),

    # Activation link
    path('activate/<uidb64>/<token>/', views.activate, name='activate'),  
]

