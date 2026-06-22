from django.db import models


class Weather(models.Model):
    city = models.CharField(max_length=100, unique=True)
    temperature = models.FloatField()
    condition = models.CharField(max_length=50)
    humidity = models.IntegerField()
    wind_speed = models.FloatField()
    updated_at = models.DateTimeField(auto_now=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.city} - {self.temperature}°C"

    class Meta:
        ordering = ['-updated_at']
