from rest_framework import viewsets, status
from rest_framework.response import Response
from rest_framework.decorators import action
from django.db.models import Q
from .models import Weather
from .serializers import WeatherSerializer


class WeatherViewSet(viewsets.ModelViewSet):
    queryset = Weather.objects.all()
    serializer_class = WeatherSerializer

    @action(detail=False, methods=['get'])
    def by_city(self, request):
        """Get weather data by city name. Query param: city=CityName"""
        city = request.query_params.get('city')
        if not city:
            return Response({'error': 'city parameter required'}, status=400)
        weather = Weather.objects.filter(city__iexact=city).first()
        if not weather:
            return Response({'error': f'Weather data for {city} not found'}, status=404)
        serializer = self.get_serializer(weather)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def by_temperature(self, request):
        """Get weather by temperature range. Query params: min_temp=X&max_temp=Y"""
        min_temp = request.query_params.get('min_temp')
        max_temp = request.query_params.get('max_temp')

        if not min_temp or not max_temp:
            return Response({'error': 'min_temp and max_temp parameters required'}, status=400)

        try:
            min_temp = float(min_temp)
            max_temp = float(max_temp)
        except ValueError:
            return Response({'error': 'Temperature values must be numbers'}, status=400)

        weather = Weather.objects.filter(temperature__gte=min_temp, temperature__lte=max_temp)
        serializer = self.get_serializer(weather, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def by_condition(self, request):
        """Get weather by condition. Query param: condition=Sunny (or Rainy, Cloudy, etc)"""
        condition = request.query_params.get('condition')
        if not condition:
            return Response({'error': 'condition parameter required'}, status=400)

        weather = Weather.objects.filter(condition__iexact=condition)
        serializer = self.get_serializer(weather, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['get'])
    def celsius_to_fahrenheit(self, request):
        """Convert Celsius to Fahrenheit. Query param: celsius=XX"""
        celsius_str = request.query_params.get('celsius')
        if celsius_str is None:
            return Response({'error': 'celsius parameter required'}, status=400)
        
        try:
            celsius = float(celsius_str)
        except ValueError:
            return Response({'error': 'celsius value must be a number'}, status=400)
        
        fahrenheit = (celsius * 9/5) + 32
        return Response({
            'celsius': celsius,
            'fahrenheit': round(fahrenheit, 1)
        })
