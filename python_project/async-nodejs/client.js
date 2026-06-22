class WeatherClient {
  constructor(baseUrl = 'http://localhost:8000/api') {
    this.baseUrl = baseUrl;
  }

  async getAllWeather() {
    try {
      const response = await fetch(`${this.baseUrl}/weather/`);
      if (response.status === 200) {
        return await response.json();
      } else {
        console.error(`Error: ${response.status}`);
        return null;
      }
    } catch (error) {
      console.error('Fetch error:', error);
      return null;
    }
  }

  async getWeatherByCity(city) {
    try {
      const response = await fetch(
        `${this.baseUrl}/weather/by_city/?city=${city}`
      );
      if (response.status === 200) {
        return await response.json();
      } else {
        console.error(`Error: ${response.status}`);
        return null;
      }
    } catch (error) {
      console.error('Fetch error:', error);
      return null;
    }
  }

  async getWeatherById(weatherId) {
    try {
      const response = await fetch(`${this.baseUrl}/weather/${weatherId}/`);
      if (response.status === 200) {
        return await response.json();
      } else {
        console.error(`Error: ${response.status}`);
        return null;
      }
    } catch (error) {
      console.error('Fetch error:', error);
      return null;
    }
  }

  async createWeather(city, temperature, condition, humidity, windSpeed) {
    try {
      const data = {
        city,
        temperature,
        condition,
        humidity,
        wind_speed: windSpeed,
      };
      const response = await fetch(`${this.baseUrl}/weather/`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(data),
      });
      if (response.status === 201) {
        return await response.json();
      } else {
        console.error(`Error: ${response.status}`);
        return null;
      }
    } catch (error) {
      console.error('Fetch error:', error);
      return null;
    }
  }

  async updateWeather(weatherId, updates) {
    try {
      const response = await fetch(`${this.baseUrl}/weather/${weatherId}/`, {
        method: 'PATCH',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(updates),
      });
      if (response.status === 200) {
        return await response.json();
      } else {
        console.error(`Error: ${response.status}`);
        return null;
      }
    } catch (error) {
      console.error('Fetch error:', error);
      return null;
    }
  }

  async deleteWeather(weatherId) {
    try {
      const response = await fetch(`${this.baseUrl}/weather/${weatherId}/`, {
        method: 'DELETE',
      });
      return response.status === 204;
    } catch (error) {
      console.error('Fetch error:', error);
      return false;
    }
  }

  async fetchMultipleCities(cities) {
    const promises = cities.map((city) => this.getWeatherByCity(city));
    return Promise.all(promises);
  }
}

if (typeof module !== 'undefined' && module.exports) {
  module.exports = WeatherClient;
}
