# project/urls.py
from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Include contacts app urls
    path('', include('contacts.urls')),

    # Login (with redirect if user already logged in)
    path(
        "login/",
        auth_views.LoginView.as_view(
            template_name="contacts/login.html",
            redirect_authenticated_user=True
        ),
        name="login"
    ),

    # Logout (redirects to login page after logout)
    path(
        "logout/",
        auth_views.LogoutView.as_view(next_page='login'),
        name="logout"
    ),
]