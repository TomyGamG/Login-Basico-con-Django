from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("login/", views.loggin, name="loggin"),
    path("register/", views.register, name="register"),
    path("logout/", views.logout, name="logout"),
    path("home/", views.home, name="home"),
    path('nuevo/', views.nuevo_post, name='nuevo_post'),
]