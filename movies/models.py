# from django.db import models

# Create your models here.

from django.db import models
from django.conf import settings

class Movie(models.Model):
    title = models.CharField(max_length=200)

class Theater(models.Model):
    name = models.CharField(max_length=200)

class Booking(models.Model):
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, db_index=True)
    theater = models.ForeignKey(Theater, on_delete=models.CASCADE, db_index=True)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

    seats = models.IntegerField()
    amount = models.DecimalField(max_digits=10, decimal_places=2)

    created_at = models.DateTimeField(auto_now_add=True, db_index=True)
    is_cancelled = models.BooleanField(default=False)