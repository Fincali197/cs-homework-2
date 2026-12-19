from django.conf import settings
from django.db import models
from django.utils import timezone


class Game(models.Model):
    player = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    start_time =  models.DateTimeField(default=timezone.now)
    finish_time = models.DateTimeField(
            blank=True, null=True)
    word = models.CharField(max_length=5)
    tries = models.IntegerField

    # максимум 6 слів по 5 літер + кома, що їх розділяє
    tried_words = models.CharField(max_length=35)

    def __str__(self):
        return self.word
