from django.db import models
from django.conf import settings
from scenarios.models import Scenario


class Vote(models.Model):
    scenario = models.ForeignKey(
        Scenario,
        on_delete=models.CASCADE,
        related_name='votes'
    )

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    choice = models.CharField(max_length=255)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['scenario', 'user'],
                name='one_vote_per_user_per_scenario'
            )
        ]

    def __str__(self):
        return f"{self.user.username} - {self.scenario.whatif}"