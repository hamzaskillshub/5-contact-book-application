# contacts/urls.py
from django.urls import path
from . import views

app_name = "contacts"

urlpatterns = [
    # Contact CRUD
    path('', views.contact_list, name='contact_list'),
    path('add/', views.contact_create, name='contact_create'),
    path('edit/<int:pk>/', views.contact_update, name='contact_update'),
    path('delete/<int:pk>/', views.contact_delete, name='contact_delete'),

    # Authentication
    path("register/", views.register, name="register"),
]