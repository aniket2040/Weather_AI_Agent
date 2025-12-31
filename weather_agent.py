import os
import streamlit as st
from typing import Optional, Tuple
from datetime import datetime, timezone as tz
import httpx

from pydantic import BaseModel, Field, field_validator
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
def get_api_keys():
    """Get API keys from Streamlit secrets or environment variables."""
    import os.path
    secrets_paths = [
        os.path.expanduser("~/.streamlit/secrets.toml"),
        ".streamlit/secrets.toml"
    ]
    secrets_exist = any(os.path.exists(path) for path in secrets_paths)
    
    if secrets_exist:
        try:
            API_KEY = st.secrets["OPENWEATHER_API_KEY"]
            GROQ_API_KEY = st.secrets["GROQ_API_KEY"]
        except KeyError:
            st.error("API keys not found in Streamlit secrets.")
            st.stop()
    else:
        # Fallback to environment variables for local development
        API_KEY = os.getenv("OPENWEATHER_API_KEY", "").strip()
        GROQ_API_KEY = os.getenv("GROQ_API_KEY", "").strip()
        if not API_KEY or not GROQ_API_KEY:
            st.error("Missing API keys. For local development, create a .env file with OPENWEATHER_API_KEY and GROQ_API_KEY. For deployment, set them in Streamlit secrets.")
            st.stop()
    return API_KEY, GROQ_API_KEY


API_KEY, GROQ_API_KEY = get_api_keys()

# ============== FIXED: Use explicit URLs ==============
WEATHER_URL = "https://api.openweathermap.org/data/2.5/weather"
FORECAST_URL = "https://api.openweathermap.org/data/2.5/forecast"


def validate_env_vars() -> Tuple[bool, str]:
    """Validate required environment variables."""
    errors = []
    if not API_KEY:
        errors.append("OPENWEATHER_API_KEY is missing")
    
    if errors:
        return False, "; ".join(errors)
    return True, "All environment variables are valid"


def test_internet_connection() -> Tuple[bool, str]:
    """Test basic internet connectivity."""
    import socket
    try:
        socket.create_connection(("8.8.8.8", 53), timeout=3)
        return True, "Internet connection is working"
    except OSError:
        return False, "No internet connection detected"


def test_api_connection() -> Tuple[bool, str]:
    """Test connection to OpenWeatherMap API."""
    import socket
    try:
        socket.gethostbyname("api.openweathermap.org")
        return True, "Successfully resolved api.openweathermap.org"
    except socket.gaierror as e:
        return False, f"DNS resolution failed: {e}"
    except Exception as e:
        return False, f"Connection test failed: {e}"


# ============== Data Models ==============

class WeatherData(BaseModel):
    """Current weather data for a location."""
    location: str = Field(..., min_length=1)
    country: str = ""
    description: str
    temperature_celsius: float
    feels_like: float = 0.0
    humidity: int = Field(..., ge=0, le=100)
    wind_speed: float = Field(..., ge=0)
    wind_direction: int = 0
    pressure: int = Field(..., gt=0)
    visibility: int = 10000
    clouds: int = 0
    sunrise: Optional[str] = None
    sunset: Optional[str] = None
    icon: str = "01d"
    timestamp: Optional[str] = None


class DailyForecast(BaseModel):
    """Single day forecast."""
    date: str
    day_name: str = ""
    temperature: float
    temp_min: float = 0.0
    temp_max: float = 0.0
    description: str
    humidity: Optional[int] = None
    wind_speed: float = 0.0
    icon: str = "01d"


class WeatherForecast(BaseModel):
    """Multi-day weather forecast."""
    location: str
    country: str = ""
    forecast: list[DailyForecast]
    
    @field_validator('forecast')
    @classmethod
    def validate_forecast_not_empty(cls, v):
        if not v:
            raise ValueError("Forecast cannot be empty")
        return v


# ============== Helper Functions ==============

def _convert_timestamp(timestamp: int, timezone_offset: int = 0) -> str:
    """Convert Unix timestamp to readable time (FIXED: no deprecation warning)."""
    dt = datetime.fromtimestamp(timestamp + timezone_offset, tz=tz.utc)
    return dt.strftime("%H:%M")


def _get_day_name(date_str: str) -> str:
    """Get day name from date string."""
    dt = datetime.strptime(date_str, "%Y-%m-%d")
    return dt.strftime("%A")


# ============== SYNC Weather Functions ==============

def fetch_weather_sync(city: str) -> WeatherData:
    """
    Fetch current weather using SYNCHRONOUS httpx client.
    """
    if not city or not city.strip():
        raise ValueError("City name cannot be empty")
    
    if not API_KEY:
        raise ValueError("OpenWeather API key is not configured")
    
    params = {
        'q': city.strip(),
        'appid': API_KEY,
        'units': 'metric'
    }
    
    try:
        with httpx.Client(timeout=30.0) as client:
            print(f"[DEBUG] Fetching weather from: {WEATHER_URL}")
            response = client.get(WEATHER_URL, params=params)
            print(f"[DEBUG] Response status: {response.status_code}")
            response.raise_for_status()
            result = response.json()
        
        if 'main' not in result or 'weather' not in result:
            raise ValueError(f"Invalid API response structure")
        
        timezone_offset = result.get('timezone', 0)
        sys_data = result.get('sys', {})
        
        return WeatherData(
            location=result['name'],
            country=sys_data.get('country', ''),
            description=result['weather'][0]['description'].capitalize(),
            temperature_celsius=round(result['main']['temp'], 1),
            feels_like=round(result['main'].get('feels_like', result['main']['temp']), 1),
            humidity=result['main']['humidity'],
            wind_speed=result['wind']['speed'],
            wind_direction=result['wind'].get('deg', 0),
            pressure=result['main']['pressure'],
            visibility=result.get('visibility', 10000),
            clouds=result.get('clouds', {}).get('all', 0),
            sunrise=_convert_timestamp(sys_data.get('sunrise', 0), timezone_offset) if sys_data.get('sunrise') else None,
            sunset=_convert_timestamp(sys_data.get('sunset', 0), timezone_offset) if sys_data.get('sunset') else None,
            icon=result['weather'][0].get('icon', '01d'),
            timestamp=datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        )
        
    except httpx.ConnectError as e:
        raise ValueError(f"Connection failed. Check your internet connection. Error: {e}")
    except httpx.TimeoutException:
        raise ValueError(f"Request timed out. Server may be slow.")
    except httpx.HTTPStatusError as e:
        if e.response.status_code == 401:
            raise ValueError("Invalid API key.")
        elif e.response.status_code == 404:
            raise ValueError(f"City '{city}' not found.")
        elif e.response.status_code == 429:
            raise ValueError("API rate limit exceeded.")
        else:
            raise ValueError(f"API error: HTTP {e.response.status_code}")
    except Exception as e:
        raise ValueError(f"Error: {type(e).__name__}: {e}")


def fetch_forecast_sync(city: str, days: int = 5) -> WeatherForecast:
    """
    Fetch weather forecast using SYNCHRONOUS httpx client.
    FIXED: Uses explicit FORECAST_URL instead of string replace.
    """
    if not city or not city.strip():
        raise ValueError("City name cannot be empty")
    
    if not API_KEY:
        raise ValueError("OpenWeather API key is not configured")
    
    days = max(1, min(days, 5))
    
    params = {
        'q': city.strip(),
        'appid': API_KEY,
        'units': 'metric',
        'cnt': days * 8  # 8 data points per day (3-hour intervals)
    }
    
    try:
        with httpx.Client(timeout=30.0) as client:
            print(f"[DEBUG] Fetching forecast from: {FORECAST_URL}")
            print(f"[DEBUG] Params: {params}")
            response = client.get(FORECAST_URL, params=params)
            print(f"[DEBUG] Response status: {response.status_code}")
            response.raise_for_status()
            result = response.json()
        
        if 'list' not in result or 'city' not in result:
            raise ValueError("Invalid forecast API response")
        
        daily_forecasts = []
        seen_dates: set[str] = set()
        
        for item in result['list']:
            date = item['dt_txt'].split(' ')[0]
            if date not in seen_dates and len(daily_forecasts) < days:
                daily_forecasts.append(DailyForecast(
                    date=date,
                    day_name=_get_day_name(date),
                    temperature=round(item['main']['temp'], 1),
                    temp_min=round(item['main'].get('temp_min', item['main']['temp']), 1),
                    temp_max=round(item['main'].get('temp_max', item['main']['temp']), 1),
                    description=item['weather'][0]['description'].capitalize(),
                    humidity=item['main'].get('humidity'),
                    wind_speed=item['wind'].get('speed', 0),
                    icon=item['weather'][0].get('icon', '01d')
                ))
                seen_dates.add(date)
        
        return WeatherForecast(
            location=result['city']['name'],
            country=result['city'].get('country', ''),
            forecast=daily_forecasts
        )
        
    except httpx.ConnectError as e:
        raise ValueError(f"Connection failed: {e}")
    except httpx.TimeoutException:
        raise ValueError("Request timed out")
    except httpx.HTTPStatusError as e:
        if e.response.status_code == 404:
            raise ValueError(f"City '{city}' not found")
        elif e.response.status_code == 401:
            raise ValueError("Invalid API key")
        raise ValueError(f"API error: HTTP {e.response.status_code}")
    except Exception as e:
        raise ValueError(f"Error: {type(e).__name__}: {e}")


# ============== AI Chat Function ==============

def chat_with_agent_sync(message: str) -> str:
    """
    Chat with AI agent - simple implementation.
    """
    # Extract city from message for weather queries
    city = None
    weather_keywords = ['weather', 'temperature', 'forecast', 'rain', 'sunny', 'cold', 'hot', 'humid', 'climate']
    
    if any(keyword in message.lower() for keyword in weather_keywords):
        # Try to extract city name
        words = message.replace('?', '').replace(',', '').replace('.', '').split()
        common_words = {
            'what', 'is', 'the', 'weather', 'in', 'like', 'today', 'tomorrow', 
            'how', 'temperature', 'forecast', 'for', 'at', 'will', 'it', 'be',
            'whats', "what's", 'tell', 'me', 'about', 'give', 'show', 'current',
            'can', 'you', 'please', 'right', 'now', 'outside', 'there'
        }
        
        for word in words:
            if word.lower() not in common_words and len(word) > 2 and word.isalpha():
                city = word.capitalize()
                break
    
    if city:
        try:
            weather = fetch_weather_sync(city)
            response = (
                f"🌤️ **Weather in {weather.location}, {weather.country}**\n\n"
                f"**Temperature:** {weather.temperature_celsius}°C (feels like {weather.feels_like}°C)\n"
                f"**Conditions:** {weather.description}\n"
                f"**Humidity:** {weather.humidity}%\n"
                f"**Wind:** {weather.wind_speed} m/s\n"
                f"**Pressure:** {weather.pressure} hPa\n"
                f"**Visibility:** {weather.visibility / 1000:.1f} km\n"
                f"**Cloud Cover:** {weather.clouds}%\n\n"
                f"🌅 Sunrise: {weather.sunrise or 'N/A'} | 🌇 Sunset: {weather.sunset or 'N/A'}"
            )
            
            # Add clothing/activity suggestions based on temperature
            temp = weather.temperature_celsius
            if temp < 0:
                response += "\n\n❄️ **Tip:** Very cold! Wear heavy winter clothing."
            elif temp < 10:
                response += "\n\n🧥 **Tip:** Cold weather. A warm jacket is recommended."
            elif temp < 20:
                response += "\n\n👕 **Tip:** Mild weather. A light jacket should be enough."
            elif temp < 30:
                response += "\n\n☀️ **Tip:** Warm weather. Light clothing recommended."
            else:
                response += "\n\n🥵 **Tip:** Hot! Stay hydrated and avoid direct sun."
            
            return response
            
        except ValueError as e:
            return f"Sorry, I couldn't fetch the weather: {e}"
    else:
        return (
            "👋 Hi! I'm your weather assistant!\n\n"
            "You can ask me things like:\n"
            "- *What's the weather in London?*\n"
            "- *How's the temperature in Tokyo?*\n"
            "- *Tell me the weather in Paris*\n"
            "- *Is it cold in New York?*\n\n"
            "Just mention a city name and I'll fetch the weather for you!"
        )


# ============== Backward Compatibility Aliases ==============

def fetch_weather_direct(city: str) -> WeatherData:
    """Alias for sync function."""
    return fetch_weather_sync(city)


def fetch_forecast_direct(city: str, days: int = 5) -> WeatherForecast:
    """Alias for sync function."""
    return fetch_forecast_sync(city, days)


def chat_with_agent(message: str) -> str:
    """Alias for sync function."""
    return chat_with_agent_sync(message)


# ============== Expose variables for app.py ==============
BASE_URL = WEATHER_URL  # For backward compatibility


# ============== Test Function ==============

def test_weather_agent():
    """Test the weather agent independently."""
    print("Testing Weather Agent...")
    print("-" * 40)
    
    # Test environment
    ok, msg = validate_env_vars()
    print(f"Environment: {'✅' if ok else '❌'} {msg}")
    
    if not ok:
        print("Cannot proceed without valid API key.")
        return
    
    # Test internet
    ok, msg = test_internet_connection()
    print(f"Internet: {'✅' if ok else '❌'} {msg}")
    
    # Test API connection
    ok, msg = test_api_connection()
    print(f"API DNS: {'✅' if ok else '❌'} {msg}")
    
    # Test weather API call
    print("\nTesting Weather API...")
    try:
        weather = fetch_weather_sync("London")
        print(f"Weather API: ✅ {weather.location}, {weather.temperature_celsius}°C, {weather.description}")
    except Exception as e:
        print(f"Weather API: ❌ {e}")
    
    # Test forecast API call
    print("\nTesting Forecast API...")
    try:
        forecast = fetch_forecast_sync("London", 3)
        print(f"Forecast API: ✅ {len(forecast.forecast)} days for {forecast.location}")
        for day in forecast.forecast:
            print(f"  - {day.day_name}: {day.temperature}°C, {day.description}")
    except Exception as e:
        print(f"Forecast API: ❌ {e}")
    
    # Test chat function
    print("\nTesting Chat Function...")
    try:
        response = chat_with_agent_sync("What's the weather in Tokyo?")
        print(f"Chat: ✅ Response received ({len(response)} chars)")
    except Exception as e:
        print(f"Chat: ❌ {e}")
    
    print("-" * 40)
    print("Test complete!")


if __name__ == "__main__":
    test_weather_agent()