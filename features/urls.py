from django.urls import path
from . import views

app_name = 'features'

urlpatterns = [
    path('', views.features_list, name='features_list'),
]
