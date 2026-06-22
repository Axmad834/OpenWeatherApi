from rest_framework import serializers
from .models import Weather


class WeatherSerializer(serializers.ModelSerializer):
    class Meta:
        model = Weather
        fields = ['id', 'city', 'temperature', 'condition', 'humidity',
                  'wind_speed', 'updated_at', 'created_at']
        read_only_fields = ['updated_at', 'created_at']
