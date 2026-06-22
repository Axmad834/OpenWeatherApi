const WeatherClient = require('./client.js');

// Helper: delay function
function delay(ms) {
  return new Promise((resolve) => setTimeout(resolve, ms));
}

async function demonstrateTimeouts() {
  const client = new WeatherClient();

  console.log('=== Timeout & Delay Operations Demo ===\n');

  // Sequential operations with delay
  console.log('Creating weather records with delays...');
  const weather1 = await client.createWeather(
    'Tokyo',
    28.0,
    'Cloudy',
    70,
    12.0
  );
  console.log('Created Tokyo:', JSON.stringify(weather1, null, 2));

  await delay(1000);
  console.log('Waiting 1 second...');

  const weather2 = await client.createWeather('Sydney', 20.0, 'Sunny', 50, 9.5);
  console.log('Created Sydney:', JSON.stringify(weather2, null, 2));

  // Timeout wrapper
  async function fetchWithTimeout(fn, timeoutMs) {
    return Promise.race([
      fn(),
      new Promise((_, reject) =>
        setTimeout(
          () => reject(new Error(`Operation timed out after ${timeoutMs}ms`)),
          timeoutMs
        )
      ),
    ]);
  }

  // Test timeout
  console.log('\nTesting timeout (5 second limit)...');
  try {
    const result = await fetchWithTimeout(
      () => client.getAllWeather(),
      5000
    );
    console.log('Fetch succeeded:', JSON.stringify(result, null, 2));
  } catch (error) {
    console.error('Fetch timeout error:', error.message);
  }

  // Concurrent operations with staggered delays
  console.log('\nStaggered concurrent operations...');
  const cities = ['New York', 'London', 'Paris'];
  const staggeredFetches = cities.map((city, index) =>
    delay(index * 500).then(() => client.getWeatherByCity(city))
  );

  const staggeredResults = await Promise.all(staggeredFetches);
  console.log('Staggered results:');
  cities.forEach((city, index) => {
    console.log(`${city}:`, JSON.stringify(staggeredResults[index], null, 2));
  });

  // Retry with timeout
  async function retryWithTimeout(fn, maxRetries = 3, timeoutMs = 5000) {
    for (let i = 0; i < maxRetries; i++) {
      try {
        console.log(`Attempt ${i + 1} of ${maxRetries}...`);
        return await fetchWithTimeout(fn, timeoutMs);
      } catch (error) {
        console.error(`Attempt ${i + 1} failed:`, error.message);
        if (i < maxRetries - 1) {
          await delay(1000 * (i + 1));
        }
      }
    }
    throw new Error('All retry attempts failed');
  }

  console.log('\nRetry with timeout...');
  try {
    const result = await retryWithTimeout(
      () => client.getWeatherByCity('TestCity'),
      2,
      5000
    );
    console.log('Retry succeeded:', result);
  } catch (error) {
    console.error('Retry failed:', error.message);
  }

  console.log('\n✓ Timeout & delay operations completed!');
}

demonstrateTimeouts().catch(console.error);
