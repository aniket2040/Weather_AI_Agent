markdown

# 🌤️ Weather AI Portal

<div align="center">

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28+-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Active-brightgreen?style=for-the-badge)

A modern, intelligent weather application powered by AI that provides real-time weather data, 5-day forecasts, and natural language interactions.

[Features](#-features) •
[Installation](#-installation) •
[Usage](#-usage) •
[Configuration](#%EF%B8%8F-configuration) •
[Troubleshooting](#-troubleshooting) •
[Contributing](#-contributing)

</div>

---

## DEPLOYED LINK - https://aiweather.streamlit.app

## 📸 Preview

┌──────────────────────────────────────────────────────────────────┐
│ 🌤️ Weather AI Portal │
│ Your intelligent weather companion │
├──────────────────────────────────────────────────────────────────┤
│ │
│ 📍 London, GB │
│ ┌──────────┐ │
│ │ ☁️ │ 15.2°C │
│ │ ~~~~ │ Partly Cloudy │
│ └──────────┘ Feels like 13.8°C │
│ │
│ 🌅 06:45 Sunrise 🌇 18:30 Sunset │
│ │
├──────────────────────────────────────────────────────────────────┤
│ 💧 65% 💨 5.2 m/s 🌡️ 1013 hPa 👁️ 10 km │
│ Humidity Wind Pressure Visibility │
├──────────────────────────────────────────────────────────────────┤
│ 📅 5-Day Forecast │
│ ┌───────┬───────┬───────┬───────┬───────┐ │
│ │ Mon │ Tue │ Wed │ Thu │ Fri │ │
│ │ 15° │ 17° │ 14° │ 12° │ 16° │ │
│ │ ☁️ │ ☀️ │ 🌧️ │ ☁️ │ ☀️ │ │
│ └───────┴───────┴───────┴───────┴───────┘ │
├──────────────────────────────────────────────────────────────────┤
│ 💬 Chat: "What's the weather in Tokyo?" │
└──────────────────────────────────────────────────────────────────┘

---

## ✨ Features

| Feature                     | Description                                             |
| --------------------------- | ------------------------------------------------------- |
| 🌡️ **Real-time Weather**    | Current temperature, humidity, wind, pressure, and more |
| 📅 **5-Day Forecast**       | Daily predictions with temperature trends               |
| 📈 **Interactive Charts**   | Beautiful Plotly visualizations                         |
| 💬 **AI Chat Assistant**    | Natural language weather queries                        |
| 🎨 **Modern UI**            | Responsive design with dynamic themes                   |
| 🌍 **Global Coverage**      | Weather data for cities worldwide                       |
| 🔄 **Unit Toggle**          | Switch between Celsius and Fahrenheit                   |
| 🔧 **Built-in Diagnostics** | Easy troubleshooting tools                              |

---

## 📁 Project Structure

Weather_AI_Agent/
├── app.py # Main Streamlit application
├── weather_agent.py # Weather API logic & data models
├── styles.py # Custom CSS styles
├── utils.py # Utility functions
├── test_connection.py # Connection testing script
├── requirements.txt # Python dependencies
└── README.md # Documentation

---

## 🚀 Installation

### Prerequisites

- Python 3.10 or higher
- OpenWeatherMap API key [Get free key](https://openweathermap.org/api)

### Step 1: Clone the Repository

```bash
git clone https://github.com/yourusername/weather-ai-portal.git
cd weather-ai-portal
```

### Step 2: Create Virtual Environment

```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# macOS/Linux
python3 -m venv .venv
source .venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure Environment

Create a .env file in the project root:

```env
OPENWEATHER_API_KEY=your_api_key_here
GROQ_API_KEY=your_groq_key_here  # Optional
```

### Step 5: Run the Application

```bash
streamlit run app.py
```

Open your browser at http://localhost:8501 🎉

📖 Usage
Search for Weather
Type any city name in the search bar:

London
New York
Tokyo, JP
Quick Cities
Click sidebar buttons for instant access to popular cities.

Chat with AI
Ask natural language questions:

"What's the weather in Paris?"
"Is it cold in Berlin?"
"Tell me about Tokyo weather"
Change Units
Toggle between °C and °F in the sidebar settings.

⚙️ Configuration
Environment Variables
Variable Required Description
OPENWEATHER_API_KEY ✅ OpenWeatherMap API key
GROQ_API_KEY ❌ Groq API key (optional, for advanced AI)
Getting API Keys
OpenWeatherMap (Required)
Visit openweathermap.org
Sign up for free account
Go to "API Keys" section
Copy your key
Groq (Optional)
Visit console.groq.com
Create account
Generate API key
🧪 Testing
Run the backend test:

bash
python weather_agent.py
Expected output:

## Testing Weather Agent...

Environment: ✅ All environment variables are valid
Internet: ✅ Internet connection is working
API DNS: ✅ Successfully resolved api.openweathermap.org
Weather API: ✅ London, 15.2°C, Partly cloudy
Forecast API: ✅ 5 days for London
Chat: ✅ Response received

---

Test complete!
🐛 Troubleshooting
Common Issues
❌ "getaddrinfo failed" Error
❌ "Invalid API Key" Error
❌ "City not found" Error
❌ App Not Loading
Run Diagnostics
Click "🔧 Run Diagnostics" in the sidebar for automated troubleshooting.

🎨 Customization
Add Quick Cities
Edit app.py:

python
quick_cities = ["London", "New York", "Tokyo", "Your City"]
Modify Colors
Edit styles.py:

python
PRIMARY_GRADIENT = "linear-gradient(135deg, #667eea 0%, #764ba2 100%)"
Change Weather Emojis
Edit styles.py:

python
emoji_map = {
'clear': '☀️',
'cloud': '☁️',
'rain': '🌧️',
}
📊 API Reference
Endpoints Used
Endpoint Purpose
/data/2.5/weather Current weather
/data/2.5/forecast 5-day forecast
Data Models
python
WeatherData:

- location: str
- temperature_celsius: float
- feels_like: float
- description: str
- humidity: int
- wind_speed: float
- pressure: int
- visibility: int
- sunrise/sunset: str

WeatherForecast:

- location: str
- forecast: list[DailyForecast]
  🤝 Contributing
  Contributions are welcome!

How to Contribute
Fork the repository
Create feature branch: git checkout -b feature/amazing-feature
Commit changes: git commit -m "Add amazing feature"
Push to branch: git push origin feature/amazing-feature
Open Pull Request
Ideas for Contribution
Hourly forecast view
Weather alerts/warnings
Air Quality Index (AQI)
Multi-language support
Weather maps integration
Geolocation support
Unit tests
API response caching
📜 License
This project is licensed under the MIT License.

MIT License

Copyright (c) 2024 [Your Name]

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
🙏 Acknowledgments
OpenWeatherMap - Weather data API
Streamlit - Web framework
Pydantic - Data validation
Plotly - Interactive charts
httpx - HTTP client
📞 Support
Issues: GitHub Issues
Discussions: GitHub Discussions
⭐ If you find this project helpful, please give it a star!

Made with ❤️ using Python & Streamlit

