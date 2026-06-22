"""
Weather API - Quick Start Guide

This file demonstrates how to use the Weather API endpoints.
See README_WEATHER_API.md for detailed documentation.

To test the API after starting the server, use curl or the provided examples below.
"""

# Example API calls:
#
# 1. List all weather data:
#    GET http://localhost:8000/api/weather/
#
# 2. Get weather by city:
#    GET http://localhost:8000/api/weather/by_city/?city=London
#
# 3. Get weather by temperature range:
#    GET http://localhost:8000/api/weather/by_temperature/?min_temp=10&max_temp=30
#
# 4. Get weather by condition:
#    GET http://localhost:8000/api/weather/by_condition/?condition=Sunny
#
# 5. Create new weather record:
#    POST http://localhost:8000/api/weather/
#    Body: {"city": "Paris", "temperature": 22, "condition": "Cloudy", "humidity": 65, "wind_speed": 8}
#
# 6. Get specific weather by ID:
#    GET http://localhost:8000/api/weather/1/;
#
# 7. Update weather record:
#    PATCH http://localhost:8000/api/weather/1/
#    Body: {"temperature": 23, "humidity": 70}
#
# 8. Delete weather record:
#    DELETE http://localhost:8000/api/weather/1/
