# Weather API - Django REST Framework

A clean, production-ready Django REST Framework weather API with 3 main query endpoints for extracting weather data.

## Quick Start

### 1. Activate Virtual Environment
```bash
source .venv/bin/activate
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Run Database Migrations
```bash
python manage.py migrate
```

### 4. Start Development Server
```bash
python manage.py runserver 0.0.0.0:8000
```

Server runs at: `http://localhost:8000`

---

## API Endpoints Overview

### Main Query Endpoints (3 Core Endpoints)

1. **Get Weather by City** - Extract weather data by city name
   ```
   GET /api/weather/by_city/?city=London
   ```
   Response:
   ```json
   {
     "id": 1,
     "city": "London",
     "temperature": 15.5,
     "condition": "Rainy",
     "humidity": 80,
     "wind_speed": 12.3,
     "updated_at": "2026-06-19T10:30:00Z",
     "created_at": "2026-06-19T09:00:00Z"
   }
   ```

2. **Get Weather by Temperature Range** - Extract weather data within temp range
   ```
   GET /api/weather/by_temperature/?min_temp=10&max_temp=30
   ```
   Response: Array of weather objects matching the temperature range

3. **Get Weather by Condition** - Extract weather data by weather condition
   ```
   GET /api/weather/by_condition/?condition=Sunny
   ```
   Response: Array of all weather records with "Sunny" condition

### Standard CRUD Endpoints

- `GET /api/weather/` - List all weather records (paginated, 100 per page)
- `POST /api/weather/` - Create new weather record
- `GET /api/weather/{id}/` - Get specific weather by ID
- `PATCH /api/weather/{id}/` - Update weather record
- `DELETE /api/weather/{id}/` - Delete weather record

---

## Project Structure

```
python_project/
│
├── weather_project/              # Django project config
│   ├── settings.py              # Project settings
│   ├── urls.py                  # URL routing (includes api/)
│   ├── wsgi.py                  # WSGI config
│   └── asgi.py                  # ASGI config
│
├── weather_api/                 # Django app
│   ├── models.py                # Weather model definition
│   │   └── Weather model: id, city, temperature, condition, humidity, wind_speed, timestamps
│   │
│   ├── views.py                 # ViewSet with 3 query endpoints
│   │   └── WeatherViewSet: by_city, by_temperature, by_condition
│   │
│   ├── serializers.py           # Serializer for Weather model
│   │   └── WeatherSerializer: converts model to/from JSON
│   │
│   ├── urls.py                  # App URL routing
│   │   └── Router registration for weather endpoint
│   │
│   ├── admin.py                 # Django admin configuration
│   │   └── Weather admin panel with filters and search
│   │
│   ├── apps.py                  # App configuration
│   ├── tests.py                 # Unit tests
│   └── migrations/              # Database schema migrations
│
├── async_client.py              # Async HTTP client with aiohttp
├── async_client_demo.py         # Demo/test script for async client
├── main.py                      # API usage examples and documentation
├── manage.py                    # Django CLI tool
├── requirements.txt             # Python dependencies
├── run_server.sh               # Shell script to start server
└── db.sqlite3                  # SQLite database (auto-created)
```

---

## Code Structure Explanation

### 1. **models.py** - Weather Model
Defines the Weather data structure stored in the database:
```python
class Weather(models.Model):
    city = CharField(max_length=100, unique=True)
    temperature = FloatField()
    condition = CharField(max_length=50)
    humidity = IntegerField()
    wind_speed = FloatField()
    updated_at = DateTimeField(auto_now=True)           # Auto-updates on save
    created_at = DateTimeField(auto_now_add=True)       # Set on creation only
    
    class Meta:
        ordering = ['-updated_at']                       # Default order by latest
```

### 2. **serializers.py** - WeatherSerializer
Converts Weather model instances to JSON and vice versa:
```python
class WeatherSerializer(ModelSerializer):
    class Meta:
        model = Weather
        fields = ['id', 'city', 'temperature', 'condition', 'humidity', 
                  'wind_speed', 'updated_at', 'created_at']
        read_only_fields = ['updated_at', 'created_at']  # Server-managed fields
```

### 3. **views.py** - WeatherViewSet (Main Logic)
Handles all API endpoints with 3 custom query methods:

```python
class WeatherViewSet(ModelViewSet):
    queryset = Weather.objects.all()
    serializer_class = WeatherSerializer
    
    # 1. Get weather by city
    @action(detail=False, methods=['get'])
    def by_city(self, request):
        city = request.query_params.get('city')
        # Returns single Weather object or 404
        
    # 2. Get weather by temperature range
    @action(detail=False, methods=['get'])
    def by_temperature(self, request):
        min_temp = request.query_params.get('min_temp')
        max_temp = request.query_params.get('max_temp')
        # Returns list of Weather objects within range
        
    # 3. Get weather by condition
    @action(detail=False, methods=['get'])
    def by_condition(self, request):
        condition = request.query_params.get('condition')
        # Returns list of Weather objects matching condition
```

### 4. **urls.py** - URL Routing
Routes API requests to the ViewSet:
```python
router = DefaultRouter()
router.register(r'weather', WeatherViewSet)
urlpatterns = [path('', include(router.urls))]
```

---

## Example Usage

### Curl Commands

Create weather data:
```bash
curl -X POST http://localhost:8000/api/weather/ \
  -H "Content-Type: application/json" \
  -d '{
    "city": "New York",
    "temperature": 22.5,
    "condition": "Sunny",
    "humidity": 65,
    "wind_speed": 8.0
  }'
```

Get weather by city:
```bash
curl http://localhost:8000/api/weather/by_city/?city=New%20York
```

Get weather by temperature (10-30°C):
```bash
curl http://localhost:8000/api/weather/by_temperature/?min_temp=10&max_temp=30
```

Get weather by condition:
```bash
curl http://localhost:8000/api/weather/by_condition/?condition=Sunny
```

### Python Client

```python
import requests

BASE_URL = 'http://localhost:8000/api'

# Get weather by city
response = requests.get(f'{BASE_URL}/weather/by_city/?city=London')
print(response.json())

# Get weather by temperature
response = requests.get(f'{BASE_URL}/weather/by_temperature/?min_temp=10&max_temp=30')
print(response.json())

# Create new weather
data = {
    'city': 'Paris',
    'temperature': 18.0,
    'condition': 'Cloudy',
    'humidity': 70,
    'wind_speed': 10.0
}
response = requests.post(f'{BASE_URL}/weather/', json=data)
print(response.json())
```

---

## Database

- **Type**: SQLite3 (file-based, included)
- **Location**: `db.sqlite3` in project root
- **Admin Panel**: `http://localhost:8000/admin/`
  - Default superuser: Create one with `python manage.py createsuperuser`

---

## Technologies

- **Django 4.2.13** - Web framework
- **Django REST Framework 3.14.0** - REST API builder
- **aiohttp 3.9.3** - Async HTTP client (optional, for async operations)
- **Python 3.8+** - Language

---

## Development

### Create Superuser
```bash
python manage.py createsuperuser
```

### Run Tests
```bash
python manage.py test
```

### Database Shell
```bash
python manage.py dbshell
```

### Collect Static Files
```bash
python manage.py collectstatic
```

---

## Files Cleaned Up

- ✅ **admin.py** - Now has Weather model admin with filters and search
- ✅ **tests.py** - Ready for unit tests
- ✅ **main.py** - Replaced with API usage documentation

---
