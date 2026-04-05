from django.urls import path
from . import views

urlpatterns = [
    path('news/', views.get_news),
    path('apod/', views.get_apod),
    path('moon/', views.get_moon_phase),
]