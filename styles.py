def get_custom_css() -> str:
    """Return custom CSS for the weather portal."""
    return """
    <style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap');
    
    /* Global Styles */
    .stApp {
        font-family: 'Poppins', sans-serif;
    }
    
    /* Main Header */
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 20px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
        box-shadow: 0 10px 40px rgba(102, 126, 234, 0.3);
    }
    
    .main-header h1 {
        font-size: 2.5rem;
        font-weight: 700;
        margin: 0;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.2);
    }
    
    .main-header p {
        font-size: 1.1rem;
        opacity: 0.9;
        margin-top: 0.5rem;
    }
    
    /* Weather Card - Main */
    .weather-card-main {
        background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
        border-radius: 25px;
        padding: 2.5rem;
        color: white;
        box-shadow: 0 15px 50px rgba(79, 172, 254, 0.4);
        position: relative;
        overflow: hidden;
    }
    
    .weather-card-main::before {
        content: '';
        position: absolute;
        top: -50%;
        right: -50%;
        width: 100%;
        height: 100%;
        background: radial-gradient(circle, rgba(255,255,255,0.1) 0%, transparent 60%);
        pointer-events: none;
    }
    
    .weather-card-main.night {
        background: linear-gradient(135deg, #2c3e50 0%, #4ca1af 100%);
    }
    
    .weather-card-main.cloudy {
        background: linear-gradient(135deg, #606c88 0%, #3f4c6b 100%);
    }
    
    .weather-card-main.rainy {
        background: linear-gradient(135deg, #373B44 0%, #4286f4 100%);
    }
    
    .city-name {
        font-size: 2rem;
        font-weight: 600;
        margin-bottom: 0.5rem;
    }
    
    .temperature-main {
        font-size: 5rem;
        font-weight: 700;
        line-height: 1;
        margin: 1rem 0;
    }
    
    .weather-description {
        font-size: 1.4rem;
        text-transform: capitalize;
        opacity: 0.95;
    }
    
    .feels-like {
        font-size: 1rem;
        opacity: 0.8;
        margin-top: 0.5rem;
    }
    
    /* Detail Cards */
    .detail-card {
        background: white;
        border-radius: 20px;
        padding: 1.5rem;
        box-shadow: 0 5px 20px rgba(0,0,0,0.08);
        text-align: center;
        transition: transform 0.3s ease, box-shadow 0.3s ease;
        border: 1px solid rgba(0,0,0,0.05);
    }
    
    .detail-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 10px 30px rgba(0,0,0,0.12);
    }
    
    .detail-icon {
        font-size: 2rem;
        margin-bottom: 0.5rem;
    }
    
    .detail-value {
        font-size: 1.8rem;
        font-weight: 600;
        color: #333;
    }
    
    .detail-label {
        font-size: 0.9rem;
        color: #888;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    /* Forecast Cards */
    .forecast-card {
        background: white;
        border-radius: 20px;
        padding: 1.5rem 1rem;
        text-align: center;
        box-shadow: 0 5px 20px rgba(0,0,0,0.08);
        transition: all 0.3s ease;
        border: 1px solid rgba(0,0,0,0.05);
    }
    
    .forecast-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 10px 30px rgba(102, 126, 234, 0.2);
        border-color: #667eea;
    }
    
    .forecast-day {
        font-weight: 600;
        color: #333;
        font-size: 1.1rem;
    }
    
    .forecast-date {
        font-size: 0.85rem;
        color: #888;
        margin-bottom: 1rem;
    }
    
    .forecast-temp {
        font-size: 1.8rem;
        font-weight: 700;
        color: #667eea;
    }
    
    .forecast-desc {
        font-size: 0.9rem;
        color: #666;
        margin-top: 0.5rem;
    }
    
    /* Chat Interface */
    .chat-container {
        background: #f8f9fa;
        border-radius: 20px;
        padding: 1.5rem;
        margin-top: 2rem;
    }
    
    .chat-message {
        padding: 1rem 1.5rem;
        border-radius: 18px;
        margin-bottom: 1rem;
        max-width: 85%;
        animation: fadeIn 0.3s ease;
    }
    
    @keyframes fadeIn {
        from { opacity: 0; transform: translateY(10px); }
        to { opacity: 1; transform: translateY(0); }
    }
    
    .user-message {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        margin-left: auto;
        border-bottom-right-radius: 5px;
    }
    
    .assistant-message {
        background: white;
        color: #333;
        border: 1px solid #e0e0e0;
        border-bottom-left-radius: 5px;
        box-shadow: 0 2px 10px rgba(0,0,0,0.05);
    }
    
    /* Search Box */
    .search-container {
        background: white;
        border-radius: 15px;
        padding: 0.5rem;
        box-shadow: 0 5px 20px rgba(0,0,0,0.1);
        margin-bottom: 2rem;
    }
    
    /* Metric Display */
    .metric-row {
        display: flex;
        justify-content: space-around;
        flex-wrap: wrap;
        gap: 1rem;
        margin-top: 2rem;
    }
    
    /* Sun Times */
    .sun-times {
        display: flex;
        justify-content: space-around;
        margin-top: 1.5rem;
        padding-top: 1.5rem;
        border-top: 1px solid rgba(255,255,255,0.2);
    }
    
    .sun-time {
        text-align: center;
    }
    
    .sun-time-icon {
        font-size: 1.5rem;
        margin-bottom: 0.3rem;
    }
    
    .sun-time-value {
        font-size: 1.1rem;
        font-weight: 500;
    }
    
    /* Loading Animation */
    .loading-container {
        display: flex;
        justify-content: center;
        align-items: center;
        padding: 3rem;
    }
    
    .loading-spinner {
        width: 50px;
        height: 50px;
        border: 4px solid #f3f3f3;
        border-top: 4px solid #667eea;
        border-radius: 50%;
        animation: spin 1s linear infinite;
    }
    
    @keyframes spin {
        0% { transform: rotate(0deg); }
        100% { transform: rotate(360deg); }
    }
    
    /* Error Message */
    .error-message {
        background: linear-gradient(135deg, #ff6b6b 0%, #ee5a5a 100%);
        color: white;
        padding: 1.5rem;
        border-radius: 15px;
        text-align: center;
        box-shadow: 0 5px 20px rgba(255, 107, 107, 0.3);
    }
    
    /* Quick Cities */
    .quick-city-btn {
        background: white;
        border: 2px solid #667eea;
        color: #667eea;
        padding: 0.5rem 1.2rem;
        border-radius: 25px;
        cursor: pointer;
        transition: all 0.3s ease;
        font-weight: 500;
    }
    
    .quick-city-btn:hover {
        background: #667eea;
        color: white;
    }
    
    /* Hide Streamlit Elements */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    .stDeployButton {display:none;}
    
    /* Responsive Adjustments */
    @media (max-width: 768px) {
        .temperature-main {
            font-size: 3.5rem;
        }
        .city-name {
            font-size: 1.5rem;
        }
    }
    </style>
    """


def get_weather_icon_url(icon_code: str) -> str:
    """Get OpenWeatherMap icon URL."""
    return f"https://openweathermap.org/img/wn/{icon_code}@4x.png"


def get_weather_emoji(description: str) -> str:
    """Get emoji based on weather description."""
    description = description.lower()
    
    emoji_map = {
        'clear': '☀️',
        'sunny': '☀️',
        'cloud': '☁️',
        'overcast': '☁️',
        'rain': '🌧️',
        'drizzle': '🌦️',
        'thunder': '⛈️',
        'storm': '⛈️',
        'snow': '❄️',
        'mist': '🌫️',
        'fog': '🌫️',
        'haze': '🌫️',
        'smoke': '💨',
        'dust': '💨',
        'sand': '💨',
        'tornado': '🌪️',
        'hurricane': '🌀',
    }
    
    for key, emoji in emoji_map.items():
        if key in description:
            return emoji
    
    return '🌡️'


def get_wind_direction(degrees: int) -> str:
    """Convert wind degrees to direction."""
    directions = ['N', 'NNE', 'NE', 'ENE', 'E', 'ESE', 'SE', 'SSE',
                  'S', 'SSW', 'SW', 'WSW', 'W', 'WNW', 'NW', 'NNW']
    index = round(degrees / 22.5) % 16
    return directions[index]


def get_background_class(description: str, icon: str) -> str:
    """Determine background class based on weather."""
    if 'n' in icon:
        return 'night'
    
    description = description.lower()
    if 'rain' in description or 'drizzle' in description:
        return 'rainy'
    elif 'cloud' in description or 'overcast' in description:
        return 'cloudy'
    
    return ''