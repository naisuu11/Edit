"""
URL configuration for my_app project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from my_app import views

urlpatterns = [
    path('', views.delete_product, name='delete_product'),
    path('add/', views.add_data, name='add_product'),
    path('delete/', views.delete, name='delete_product'),
    path('delete-product/<int:product_id>/', views.delete_product, name='delete_product' ),
    path('edit/<int:product_id>/', views.edit_product, name='edit_product'),

]
