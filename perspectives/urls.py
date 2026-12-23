from django.urls import path
from . import views

urlpatterns = [
    path(
        'scenario/<int:scenario_id>/perspectives/',
        views.add_perspective,
        name='add_perspective'
    ),
]