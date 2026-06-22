const WeatherClient = require('./client.js');

function demonstratePromises() {
  const client = new WeatherClient();

  console.log('=== Promise Operations Demo ===\n');

  // Promise chain: create weather, then fetch all
  console.log('Creating weather and fetching all...');
  client
    .createWeather('Paris', 22.0, 'Partly Cloudy', 55, 8.5)
    .then((weather1) => {
      console.log('Created:', JSON.stringify(weather1, null, 2));
      return client.createWeather('Berlin', 18.5, 'Rainy', 75, 12.0);
    })
    .then((weather2) => {
      console.log('Created:', JSON.stringify(weather2, null, 2));
      return client.getAllWeather();
    })
    .then((allWeather) => {
      console.log('\nAll weather:', JSON.stringify(allWeather, null, 2));
    })
    .catch((error) => {
      console.error('Error in promise chain:', error);
    });

  // Promise.all: fetch multiple cities concurrently
  console.log('\nFetching multiple cities concurrently...');
  const cities = ['New York', 'London', 'Paris'];
  const promises = cities.map((city) => client.getWeatherByCity(city));

  Promise.all(promises)
    .then((results) => {
      console.log(`Fetched ${results.length} cities:`);
      cities.forEach((city, index) => {
        console.log(`${city}:`, JSON.stringify(results[index], null, 2));
      });
    })
    .catch((error) => {
      console.error('Error fetching cities:', error);
    });

  // Promise.race: fetch first successful result
  console.log('\nRacing promises...');
  const racePromises = [
    client.getWeatherByCity('Amsterdam'),
    client.getWeatherByCity('Rome'),
  ];

  Promise.race(racePromises)
    .then((result) => {
      console.log('First result:', JSON.stringify(result, null, 2));
    })
    .catch((error) => {
      console.error('Error in race:', error);
    });


}

demonstratePromises();
