from django.urls import path

from . import views

app_name = 'lounge'

urlpatterns = [
    path('', views.home, name='home'),
    path('menu/', views.menu, name='menu'),
    path('menu/<slug:slug>/', views.category, name='category'),
]
