
from django.urls import path
from . import views

urlpatterns = [
    path(
        'my-perspectives/',
        views.my_perspectives,
        name='my_perspectives'
    ),
]
