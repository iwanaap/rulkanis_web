from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('', views.home, name='home'),
    path('how-to-play/', views.how_to_play, name='how_to_play'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
]
