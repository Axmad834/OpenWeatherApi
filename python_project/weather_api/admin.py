from django.contrib import admin
from .models import Weather


@admin.register(Weather)
class WeatherAdmin(admin.ModelAdmin):
    list_display = ['city', 'temperature', 'condition', 'humidity', 'updated_at']
    search_fields = ['city']
    list_filter = ['condition', 'updated_at']
