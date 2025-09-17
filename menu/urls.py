from django.urls import path
from . import views

app_name = 'menu'

urlpatterns = [
    path('', views.menu_list_view, name='menu_list'),
    path('create/', views.ThreadCreateView, name='menu_create'),
]