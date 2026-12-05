from django.db import models

class Movie(models.Model):
    title = models.CharField(max_length=100)
    fare = models.FloatField()
    remaning_seat = models.IntegerField()