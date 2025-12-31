import asyncio
from typing import Callable, Any
from functools import wraps


def run_async(func: Callable) -> Callable:
    """Decorator to run async functions in sync context."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        return asyncio.run(func(*args, **kwargs))
    return wrapper


def format_temperature(temp: float, unit: str = "C") -> str:
    """Format temperature with unit."""
    if unit == "F":
        temp = (temp * 9/5) + 32
        return f"{temp:.1f}°F"
    return f"{temp:.1f}°C"


def format_visibility(visibility: int) -> str:
    """Format visibility in km."""
    km = visibility / 1000
    return f"{km:.1f} km"


def format_wind_speed(speed: float, unit: str = "ms") -> str:
    """Format wind speed."""
    if unit == "kmh":
        speed = speed * 3.6
        return f"{speed:.1f} km/h"
    elif unit == "mph":
        speed = speed * 2.237
        return f"{speed:.1f} mph"
    return f"{speed:.1f} m/s"


def get_uv_index_level(uv: float) -> tuple[str, str]:
    """Get UV index level and color."""
    if uv <= 2:
        return "Low", "#4CAF50"
    elif uv <= 5:
        return "Moderate", "#FFC107"
    elif uv <= 7:
        return "High", "#FF9800"
    elif uv <= 10:
        return "Very High", "#F44336"
    else:
        return "Extreme", "#9C27B0"


def get_humidity_level(humidity: int) -> tuple[str, str]:
    """Get humidity comfort level."""
    if humidity < 30:
        return "Dry", "#FFC107"
    elif humidity <= 60:
        return "Comfortable", "#4CAF50"
    elif humidity <= 80:
        return "Humid", "#FF9800"
    else:
        return "Very Humid", "#F44336"


def get_aqi_level(aqi: int) -> tuple[str, str]:
    """Get Air Quality Index level."""
    levels = [
        (50, "Good", "#4CAF50"),
        (100, "Moderate", "#FFC107"),
        (150, "Unhealthy for Sensitive Groups", "#FF9800"),
        (200, "Unhealthy", "#F44336"),
        (300, "Very Unhealthy", "#9C27B0"),
        (500, "Hazardous", "#6D4C41"),
    ]
    for threshold, level, color in levels:
        if aqi <= threshold:
            return level, color
    return "Hazardous", "#6D4C41"