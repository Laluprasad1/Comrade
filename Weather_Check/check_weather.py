import requests
from bs4 import BeautifulSoup
import json

def get_weather_by_address(address):
    """Get weather for a location using multiple fallback methods."""
    
    # Method 1: Try wttr.in (free, no API key needed)
    try:
        url = f"https://wttr.in/{address}?format=j1"
        response = requests.get(url, timeout=8)
        if response.status_code == 200:
            data = response.json()
            if data and 'current_condition' in data:
                current = data['current_condition'][0]
                temp = current['temp_C']
                desc = current['weatherDesc'][0]['value']
                humidity = current['humidity']
                return f"Weather in {address}: {desc}, {temp}°C, Humidity: {humidity}%"
    except Exception as e:
        print(f"wttr.in failed: {e}")
        pass
    
    # Method 2: Try open-meteo.com (free, no API key, very reliable)
    try:
        # First geocode the location
        geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={address}&count=1&language=en&format=json"
        geo_response = requests.get(geo_url, timeout=8)
        if geo_response.status_code == 200:
            geo_data = geo_response.json()
            if geo_data.get('results'):
                location = geo_data['results'][0]
                lat, lon = location['latitude'], location['longitude']
                
                # Get weather
                weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m,weather_code,humidity&temperature_unit=celsius"
                weather_response = requests.get(weather_url, timeout=8)
                if weather_response.status_code == 200:
                    weather_data = weather_response.json()
                    current = weather_data['current']
                    temp = current['temperature_2m']
                    humidity = current['humidity']
                    # Simple weather description based on code
                    weather_codes = {0: 'Clear', 1: 'Cloudy', 2: 'Overcast', 3: 'Rainy', 45: 'Foggy', 80: 'Rainy'}
                    desc = weather_codes.get(current['weather_code'], 'Weather data available')
                    return f"Weather in {address}: {desc}, {temp}°C, Humidity: {humidity}%"
    except Exception as e:
        print(f"open-meteo failed: {e}")
        pass
    
    # Method 3: Fallback to Google (old HTML structure, may not work)
    try:
        search_url = f"https://www.google.com/search?q=weather+{address.replace(' ', '+')}"
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        }
        response = requests.get(search_url, headers=headers, timeout=8)
        
        if response.status_code == 200:
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # Try to find weather data
            try:
                location = soup.find("div", attrs={"id": "wob_loc"})
                weather = soup.find("span", attrs={"id": "wob_dc"})
                temp = soup.find("span", attrs={"id": "wob_tm"})
                
                if location and weather and temp:
                    weather_report = f"Weather in {location.text}: {weather.text}, {temp.text}°C"
                    return weather_report
            except Exception:
                pass
    except Exception as e:
        print(f"Google fallback failed: {e}")
        pass
    
    # All methods failed
    return f"Could not retrieve weather for {address}. Try searching online."

