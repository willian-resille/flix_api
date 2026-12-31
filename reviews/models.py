from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

from movies.models import Movie


# Create your models here.
class Review(models.Model):
    movie = models.ForeignKey(
        Movie,
        on_delete=models.PROTECT,
        related_name='reviews'
    )
    stars = models.IntegerField(
        validators=[
            MinValueValidator(1, message='Stars must be at least 1'),
            MaxValueValidator(5, message='Stars must be at most 5')
        ]
    )

    comment = models.TextField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f'Review for {self.movie.title} - Stars: {self.stars}'
