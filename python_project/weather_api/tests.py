from django.test import TestCase
from rest_framework.test import APIClient
from rest_framework import status
from .models import Weather


class WeatherModelTest(TestCase):
    """Test Weather model"""
    
    def setUp(self):
        self.weather = Weather.objects.create(
            city="London",
            temperature=15.5,
            condition="Rainy",
            humidity=78,
            wind_speed=12.3
        )
    
    def test_weather_creation(self):
        self.assertEqual(self.weather.city, "London")
        self.assertEqual(self.weather.temperature, 15.5)
        self.assertEqual(self.weather.condition, "Rainy")
    
    def test_weather_str_representation(self):
        expected_str = f"London - 15.5°C"
        self.assertEqual(str(self.weather), expected_str)


class WeatherAPITest(TestCase):
    """Test Weather API endpoints"""
    
    def setUp(self):
        self.client = APIClient()
        self.weather1 = Weather.objects.create(
            city="London", temperature=15.5, condition="Rainy",
            humidity=78, wind_speed=12.3
        )
        self.weather2 = Weather.objects.create(
            city="Paris", temperature=18.2, condition="Cloudy",
            humidity=65, wind_speed=8.5
        )
        self.weather3 = Weather.objects.create(
            city="Tokyo", temperature=25.0, condition="Sunny",
            humidity=55, wind_speed=5.2
        )
    

    
    def test_create_weather(self):
        """Test POST /api/weather/"""
        data = {
            "city": "Berlin",
            "temperature": 12.0,
            "condition": "Cloudy",
            "humidity": 70,
            "wind_speed": 10.0
        }
        response = self.client.post('/api/weather/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Weather.objects.count(), 4)
    
    def test_retrieve_weather_by_id(self):
        """Test GET /api/weather/{id}/"""
        weather = Weather.objects.first()
        response = self.client.get(f'/api/weather/{weather.id}/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['city'], weather.city)
    
    def test_update_weather(self):
        """Test PUT /api/weather/{id}/"""
        weather = self.weather1
        data = {
            "city": "London",
            "temperature": 20.0,
            "condition": "Sunny",
            "humidity": 60,
            "wind_speed": 5.0
        }
        response = self.client.put(f'/api/weather/{weather.id}/', data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        weather.refresh_from_db()
        self.assertEqual(weather.temperature, 20.0)
        self.assertEqual(weather.condition, "Sunny")
    
    def test_partial_update_weather(self):
        """Test PATCH /api/weather/{id}/"""
        weather = self.weather1
        data = {"temperature": 17.5}
        response = self.client.patch(f'/api/weather/{weather.id}/', data)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        weather.refresh_from_db()
        self.assertEqual(weather.temperature, 17.5)
    
    def test_delete_weather(self):
        """Test DELETE /api/weather/{id}/"""
        weather = self.weather1
        response = self.client.delete(f'/api/weather/{weather.id}/')
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Weather.objects.count(), 2)
    
   


class TemperatureConversionTest(TestCase):
    """Test Celsius to Fahrenheit conversion feature"""
    
    def setUp(self):
        self.client = APIClient()
    
    def test_celsius_to_fahrenheit_conversion(self):
        """Test basic conversion: 0°C = 32°F"""
        response = self.client.get('/api/weather/celsius_to_fahrenheit/?celsius=0')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('celsius', response.data)
        self.assertIn('fahrenheit', response.data)
        self.assertEqual(response.data['celsius'], 0)
        self.assertEqual(response.data['fahrenheit'], 32)
    
    def test_positive_temperature_conversion(self):
        """Test conversion: 25°C = 77°F"""
        response = self.client.get('/api/weather/celsius_to_fahrenheit/?celsius=25')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['celsius'], 25)
        self.assertEqual(response.data['fahrenheit'], 77)
    
    