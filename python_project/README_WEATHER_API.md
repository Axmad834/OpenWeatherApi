# DRF Weather API with Async Client

A simple Django REST Framework weather API with an async Python client using aiohttp.

## Project Structure

```
python_project/
├── weather_project/          # Django project settings
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── weather_api/              # Django app
│   ├── models.py             # Weather model
│   ├── serializers.py        # DRF serializers
│   ├── views.py              # ViewSet for API endpoints
│   ├── urls.py               # URL routing
│   └── migrations/           # Database migrations
├── async_client.py           # Async client using aiohttp
├── manage.py
└── requirements.txt
```

## Installation

### 1. Set up virtual environment
```bash
source .venv/bin/activate
pip install -r requirements.txt
```

### 2. Run migrations
```bash
python manage.py migrate
```

### 3. Start the development server
```bash
python manage.py runserver 0.0.0.0:8000
```

The API will be available at `http://localhost:8000/api/`

## API Endpoints

### Weather CRUD Operations
- `GET /api/weather/` - List all weather records
- `POST /api/weather/` - Create new weather record
- `GET /api/weather/{id}/` - Retrieve weather by ID
- `PATCH /api/weather/{id}/` - Update weather record
- `DELETE /api/weather/{id}/` - Delete weather record

### Custom Query Endpoints
- `GET /api/weather/by_city/?city=New York` - Get weather by city name
- `GET /api/weather/by_temperature/?min_temp=10&max_temp=30` - Get weather by temperature range
- `GET /api/weather/by_condition/?condition=Sunny` - Get weather by weather condition (Sunny, Rainy, Cloudy, etc.)

## Using the Async Client

### Basic Usage
```python
import asyncio
from async_client import WeatherClient

async def main():
    client = WeatherClient('http://localhost:8000/api')
    
    # Create weather data
    weather = await client.create_weather(
        'New York', 25.5, 'Sunny', 65, 10.0
    )
    
    # Fetch all weather
    all_weather = await client.get_all_weather()
    
    # Get weather by city
    ny_weather = await client.get_weather_by_city('New York')
    
    # Fetch multiple cities concurrently
    results = await client.fetch_multiple_cities(
        ['New York', 'London', 'Tokyo']
    )
    
    # Update weather
    updated = await client.update_weather(weather['id'], temperature=26.0)
    
    # Delete weather
    await client.delete_weather(weather['id'])

asyncio.run(main())
```

### Running the Test Script
```bash
python async_client.py
```

This will demonstrate all CRUD operations and concurrent fetching.

## API Response Format

### Weather Object
```json
{
  "id": 1,
  "city": "New York",
  "temperature": 25.5,
  "condition": "Sunny",
  "humidity": 65,
  "wind_speed": 10.0,
  "updated_at": "2026-06-19T10:33:21.102292Z",
  "created_at": "2026-06-19T10:33:21.102349Z"
}
```

## Features

- ✅ Simple CRUD API with DRF
- ✅ Async/await client with aiohttp
- ✅ Concurrent requests support
- ✅ City-based weather lookup
- ✅ Minimal, clean code
- ✅ SQLite database

## Admin Panel

Access Django admin at `http://localhost:8000/admin/` to view and manage weather records.

## Technologies Used

- Django 4.2.13
- Django REST Framework 3.14.0
- aiohttp 3.9.3
- Python 3.8+
