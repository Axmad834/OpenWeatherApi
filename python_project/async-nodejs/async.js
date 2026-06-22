const WeatherClient = require('./client.js');

async function demonstrateAsync() {
  const client = new WeatherClient();

  console.log('=== Async/Await Operations Demo ===\n');

  // Create weather data
  console.log('Creating weather data...');
  const weather1 = await client.createWeather(
    'New York',
    25.5,
    'Sunny',
    65,
    10.0
  );
  console.log('Created:', JSON.stringify(weather1, null, 2));

  const weather2 = await client.createWeather(
    'London',
    15.2,
    'Rainy',
    80,
    15.5
  );
  console.log('Created:', JSON.stringify(weather2, null, 2));

  // Fetch all weather
  console.log('\nFetching all weather data...');
  const allWeather = await client.getAllWeather();
  console.log('All weather:', JSON.stringify(allWeather, null, 2));

  // Fetch weather by city
  console.log('\nFetching weather by city...');
  const nyWeather = await client.getWeatherByCity('New York');
  console.log('New York weather:', JSON.stringify(nyWeather, null, 2));

  // Fetch multiple cities
  console.log('\nFetching multiple cities concurrently...');
  const cities = ['New York', 'London'];
  const results = await client.fetchMultipleCities(cities);
  cities.forEach((city, index) => {
    console.log(`${city}:`, JSON.stringify(results[index], null, 2));
  });

  // Update weather data
  if (weather1) {
    console.log('\nUpdating weather data...');
    const updated = await client.updateWeather(weather1.id, {
      temperature: 26.0,
    });
    console.log('Updated:', JSON.stringify(updated, null, 2));
  }

  console.log('\n✓ All async operations completed!');
}

demonstrateAsync().catch(console.error);
