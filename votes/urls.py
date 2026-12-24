from django.urls import path
from . import views

urlpatterns = [
    path(
        'vote/<int:scenario_id>/',
        views.cast_vote,
        name='cast_vote'
    ),
    path(
        'voting-history/',
        views.voting_history,
        name='voting_history'
    ),
]