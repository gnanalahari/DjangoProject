from django.urls import path
from . import views

urlpatterns = [
    path('', views.application_form, name='form'),
]
