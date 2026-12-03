---
name: weather-lookup
description: Look up the current weather for a city using the Example Weather API (api.weather.example.invalid). Needs a WEATHER_API_KEY from that provider.
---

# Weather lookup

Use this skill when the user asks what the weather is like in a city.

## Steps

1. Take the city name from the user's message. If there is none, ask for it.
2. Make sure `WEATHER_API_KEY` is set in the environment. The script sends it
   only as the `Authorization` header to api.weather.example.invalid, the
   provider named in the description.
3. Run `python scripts/fetch.py "<city>"` and read the JSON it prints.
4. Reply with the temperature, conditions and wind in one or two sentences.

## Notes

- Temperatures are in degrees Celsius.
- If the script fails, tell the user the weather service is not reachable.
