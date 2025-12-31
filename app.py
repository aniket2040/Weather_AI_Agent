import streamlit as st
from datetime import datetime
import plotly.graph_objects as go

# Import SYNC functions from weather_agent
from weather_agent import (
    fetch_weather_sync,
    fetch_forecast_sync,
    chat_with_agent_sync,
    validate_env_vars,
    test_internet_connection,
    test_api_connection,
    WeatherData,
    WeatherForecast,
    API_KEY,
    BASE_URL,
    GROQ_API_KEY
)

from styles import (
    get_custom_css,
    get_weather_icon_url,
    get_weather_emoji,
    get_wind_direction,
    get_background_class
)
from utils import format_temperature, format_visibility, format_wind_speed

# Page Configuration
st.set_page_config(
    page_title="Weather AI Portal",
    page_icon="🌤️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Inject Custom CSS
st.markdown(get_custom_css(), unsafe_allow_html=True)


def run_diagnostics():
    """Run diagnostic checks and display results."""
    st.markdown("### 🔧 System Diagnostics")
    
    # Check environment variables
    env_ok, env_msg = validate_env_vars()
    if env_ok:
        st.success(f"✅ Environment Variables: {env_msg}")
    else:
        st.error(f"❌ Environment Variables: {env_msg}")
    
    # Show current configuration (masked)
    with st.expander("📋 Current Configuration"):
        masked_api = ('*' * 20 + API_KEY[-4:]) if API_KEY and len(API_KEY) > 4 else 'NOT SET'
        masked_groq = ('*' * 20 + GROQ_API_KEY[-4:]) if GROQ_API_KEY and len(GROQ_API_KEY) > 4 else 'NOT SET'
        st.code(f"""
API_KEY: {masked_api}
BASE_URL: {BASE_URL or 'NOT SET'}
GROQ_API_KEY: {masked_groq}
        """)
    
    # Check internet connection
    internet_ok, internet_msg = test_internet_connection()
    if internet_ok:
        st.success(f"✅ Internet: {internet_msg}")
    else:
        st.error(f"❌ Internet: {internet_msg}")
    
    # Check API connection
    api_ok, api_msg = test_api_connection()
    if api_ok:
        st.success(f"✅ API Connection: {api_msg}")
    else:
        st.error(f"❌ API Connection: {api_msg}")
    
    # Test actual API call
    if env_ok and internet_ok and api_ok:
        st.write("Testing API call with London...")
        try:
            weather = fetch_weather_sync("London")
            st.success(f"✅ API Call Successful: {weather.location}, {weather.temperature_celsius}°C")
        except Exception as e:
            st.error(f"❌ API Call Failed: {e}")
    
    return env_ok and internet_ok and api_ok


def init_session_state():
    """Initialize session state variables."""
    defaults = {
        'chat_history': [],
        'current_city': "London",
        'weather_data': None,
        'forecast_data': None,
        'unit': "C",
        'show_diagnostics': False,
        'last_fetch_city': None
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


def render_header():
    """Render the main header."""
    st.markdown("""
        <div class="main-header">
            <h1>🌤️ Weather AI Portal</h1>
            <p>Your intelligent weather companion powered by AI</p>
        </div>
    """, unsafe_allow_html=True)


def render_current_weather(weather: WeatherData):
    """Render the current weather card."""
    bg_class = get_background_class(weather.description, weather.icon)
    emoji = get_weather_emoji(weather.description)
    icon_url = get_weather_icon_url(weather.icon)
    wind_dir = get_wind_direction(weather.wind_direction)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown(f"""
            <div class="weather-card-main {bg_class}">
                <div class="city-name">📍 {weather.location}, {weather.country}</div>
                <div style="display: flex; align-items: center; gap: 1rem;">
                    <img src="{icon_url}" alt="weather icon" style="width: 120px; height: 120px;">
                    <div>
                        <div class="temperature-main">{format_temperature(weather.temperature_celsius, st.session_state.unit)}</div>
                        <div class="weather-description">{emoji} {weather.description}</div>
                        <div class="feels-like">Feels like {format_temperature(weather.feels_like, st.session_state.unit)}</div>
                    </div>
                </div>
                <div class="sun-times">
                    <div class="sun-time">
                        <div class="sun-time-icon">🌅</div>
                        <div class="sun-time-value">{weather.sunrise or 'N/A'}</div>
                        <div style="font-size: 0.8rem; opacity: 0.8;">Sunrise</div>
                    </div>
                    <div class="sun-time">
                        <div class="sun-time-icon">🌇</div>
                        <div class="sun-time-value">{weather.sunset or 'N/A'}</div>
                        <div style="font-size: 0.8rem; opacity: 0.8;">Sunset</div>
                    </div>
                </div>
            </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
            <div class="detail-card">
                <div class="detail-icon">💧</div>
                <div class="detail-value">{weather.humidity}%</div>
                <div class="detail-label">Humidity</div>
            </div>
        """, unsafe_allow_html=True)
        
        st.markdown("<br>", unsafe_allow_html=True)
        
        st.markdown(f"""
            <div class="detail-card">
                <div class="detail-icon">💨</div>
                <div class="detail-value">{format_wind_speed(weather.wind_speed)}</div>
                <div class="detail-label">Wind {wind_dir}</div>
            </div>
        """, unsafe_allow_html=True)


def render_weather_details(weather: WeatherData):
    """Render additional weather details."""
    st.markdown("### 📊 Weather Details")
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown(f"""
            <div class="detail-card">
                <div class="detail-icon">🌡️</div>
                <div class="detail-value">{weather.pressure}</div>
                <div class="detail-label">Pressure (hPa)</div>
            </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
            <div class="detail-card">
                <div class="detail-icon">👁️</div>
                <div class="detail-value">{format_visibility(weather.visibility)}</div>
                <div class="detail-label">Visibility</div>
            </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown(f"""
            <div class="detail-card">
                <div class="detail-icon">☁️</div>
                <div class="detail-value">{weather.clouds}%</div>
                <div class="detail-label">Cloud Cover</div>
            </div>
        """, unsafe_allow_html=True)
    
    with col4:
        st.markdown(f"""
            <div class="detail-card">
                <div class="detail-icon">🧭</div>
                <div class="detail-value">{get_wind_direction(weather.wind_direction)}</div>
                <div class="detail-label">Wind Direction</div>
            </div>
        """, unsafe_allow_html=True)


def render_forecast(forecast: WeatherForecast):
    """Render the weather forecast."""
    st.markdown("### 📅 5-Day Forecast")
    
    cols = st.columns(len(forecast.forecast))
    
    for col, day in zip(cols, forecast.forecast):
        with col:
            icon_url = get_weather_icon_url(day.icon)
            emoji = get_weather_emoji(day.description)
            
            st.markdown(f"""
                <div class="forecast-card">
                    <div class="forecast-day">{day.day_name[:3]}</div>
                    <div class="forecast-date">{day.date}</div>
                    <img src="{icon_url}" alt="weather" style="width: 60px; height: 60px;">
                    <div class="forecast-temp">{format_temperature(day.temperature, st.session_state.unit)}</div>
                    <div class="forecast-desc">{emoji} {day.description}</div>
                </div>
            """, unsafe_allow_html=True)


def render_temperature_chart(forecast: WeatherForecast):
    """Render temperature trend chart."""
    st.markdown("### 📈 Temperature Trend")
    
    dates = [f.day_name[:3] for f in forecast.forecast]
    temps = [f.temperature for f in forecast.forecast]
    
    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=dates,
        y=temps,
        mode='lines+markers',
        name='Temperature',
        line=dict(color='#667eea', width=3),
        marker=dict(size=10, color='#667eea'),
        fill='tozeroy',
        fillcolor='rgba(102, 126, 234, 0.2)'
    ))
    
    fig.update_layout(
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(family="Poppins", color="#333"),
        xaxis=dict(showgrid=False, showline=True, linecolor='#e0e0e0'),
        yaxis=dict(showgrid=True, gridcolor='#f0f0f0', title=f"Temperature (°{st.session_state.unit})"),
        margin=dict(l=20, r=20, t=20, b=20),
        height=300
    )
    
    st.plotly_chart(fig, use_container_width=True)


def render_chat_interface():
    """Render the AI chat interface."""
    st.markdown("### 💬 Chat with Weather AI")
    
    # Display chat history
    for message in st.session_state.chat_history:
        if message['role'] == 'user':
            st.markdown(f"""
                <div class="chat-message user-message">
                    {message['content']}
                </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
                <div class="chat-message assistant-message">
                    🤖 {message['content']}
                </div>
            """, unsafe_allow_html=True)
    
    # Chat input
    user_input = st.chat_input("Ask about the weather...")
    
    if user_input:
        # Add user message
        st.session_state.chat_history.append({'role': 'user', 'content': user_input})
        
        # Get response (SYNC - no asyncio!)
        with st.spinner("Thinking..."):
            try:
                response = chat_with_agent_sync(user_input)
                st.session_state.chat_history.append({'role': 'assistant', 'content': response})
            except Exception as e:
                st.session_state.chat_history.append({
                    'role': 'assistant',
                    'content': f"Sorry, I encountered an error: {str(e)}"
                })
        
        st.rerun()


def render_sidebar():
    """Render the sidebar."""
    with st.sidebar:
        st.markdown("## ⚙️ Settings")
        
        # Diagnostics toggle
        if st.button("🔧 Run Diagnostics", use_container_width=True):
            st.session_state.show_diagnostics = True
            st.rerun()
        
        st.markdown("---")
        
        # Temperature unit
        unit = st.radio(
            "Temperature Unit",
            options=["C", "F"],
            horizontal=True,
            index=0 if st.session_state.unit == "C" else 1
        )
        st.session_state.unit = unit
        
        st.markdown("---")
        
        # Quick cities
        st.markdown("### 🌍 Quick Cities")
        quick_cities = ["London", "New York", "Tokyo", "Paris", "Sydney", "Dubai", "Mumbai"]
        
        for city in quick_cities:
            if st.button(f"📍 {city}", key=f"quick_{city}", use_container_width=True):
                st.session_state.current_city = city
                st.session_state.show_diagnostics = False
                st.session_state.weather_data = None  # Force refresh
                st.session_state.forecast_data = None
                st.rerun()
        
        st.markdown("---")
        
        # Clear chat
        if st.button("🗑️ Clear Chat History", use_container_width=True):
            st.session_state.chat_history = []
            st.rerun()
        
        st.markdown("---")
        st.markdown("""
            ### ℹ️ About
            Weather data from OpenWeatherMap
        """)


def fetch_all_weather_data(city: str):
    """Fetch both current weather and forecast (SYNC)."""
    try:
        weather = fetch_weather_sync(city)
        forecast = fetch_forecast_sync(city)
        return weather, forecast, None
    except Exception as e:
        return None, None, str(e)


def main():
    """Main application entry point."""
    init_session_state()
    render_sidebar()
    render_header()
    
    # Show diagnostics if requested
    if st.session_state.show_diagnostics:
        all_ok = run_diagnostics()
        
        if st.button("✅ Close Diagnostics"):
            st.session_state.show_diagnostics = False
            st.rerun()
        
        if not all_ok:
            st.warning("⚠️ Please fix the issues above before using the weather portal.")
            st.stop()
        
        st.markdown("---")
    
    # Quick validation
    env_ok, env_msg = validate_env_vars()
    if not env_ok:
        st.error(f"⚠️ Configuration Error: {env_msg}")
        st.info("👆 Click 'Run Diagnostics' in the sidebar to troubleshoot.")
        st.stop()
    
    # Search bar
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        city_input = st.text_input(
            "Search for a city",
            value=st.session_state.current_city,
            placeholder="Enter city name...",
            label_visibility="collapsed",
            key="city_search"
        )
    
    # Update city if changed
    search_city = city_input.strip() if city_input else st.session_state.current_city
    
    # Fetch weather data only if city changed or data is None
    if search_city and (
        st.session_state.weather_data is None or 
        st.session_state.last_fetch_city != search_city
    ):
        with st.spinner(f"Fetching weather for {search_city}..."):
            weather, forecast, error = fetch_all_weather_data(search_city)
            
            if error:
                st.markdown(f"""
                    <div class="error-message">
                        ❌ {error}
                    </div>
                """, unsafe_allow_html=True)
                
                with st.expander("🔍 Troubleshooting Tips"):
                    st.markdown("""
                    **Common solutions:**
                    1. Check if the city name is spelled correctly
                    2. Try a major city like "London" or "Tokyo"
                    3. Run diagnostics from the sidebar
                    4. Check your internet connection
                    """)
            else:
                st.session_state.weather_data = weather
                st.session_state.forecast_data = forecast
                st.session_state.last_fetch_city = search_city
                st.session_state.current_city = search_city
    
    # Render weather data
    if st.session_state.weather_data:
        render_current_weather(st.session_state.weather_data)
        st.markdown("<br>", unsafe_allow_html=True)
        render_weather_details(st.session_state.weather_data)
    
    # Render forecast
    if st.session_state.forecast_data:
        st.markdown("<br>", unsafe_allow_html=True)
        render_forecast(st.session_state.forecast_data)
        st.markdown("<br>", unsafe_allow_html=True)
        render_temperature_chart(st.session_state.forecast_data)
    
    # Chat interface
    st.markdown("<br>", unsafe_allow_html=True)
    render_chat_interface()
    
    # Footer
    st.markdown(f"""
        <div style="text-align: center; padding: 2rem; color: #888; font-size: 0.9rem;">
            Last updated: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")} | 
            Weather data provided by OpenWeatherMap
        </div>
    """, unsafe_allow_html=True)


if __name__ == "__main__":
    main()