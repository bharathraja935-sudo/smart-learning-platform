from django.urls import path

from .views import (
    home,
    register,
    user_login,
    dashboard,
    user_logout
)

urlpatterns = [
    path('', home, name='home'),

    path(
        'register/',
        register,
        name='register'
    ),

    path(
        'login/',
        user_login,
        name='login'
    ),

    path(
        'dashboard/',
        dashboard,
        name='dashboard'
    ),

    path(
        'logout/',
        user_logout,
        name='logout'
    ),
]