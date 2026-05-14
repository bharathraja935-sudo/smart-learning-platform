from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', views.login, name='login'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('courses/', views.courses, name='courses'),
    path('profile/', views.profile, name='profile'),
    path('quiz/', views.quiz, name='quiz'),
    path('certificate/', views.certificate, name='certificate'),
    path('chatbot/', views.chatbot, name='chatbot'),
    path('analytics/', views.analytics, name='analytics'),
    path('contact/', views.contact, name='contact'),
    path('about/', views.about, name='about'),
]