# WeatherLog

A small Flask web app that looks up live weather for any city in the world and displays it as a "station report" card with an animated weather icon.

## Features

- Search any city by name
- Live current weather (temperature, feels-like, humidity, wind speed & direction, pressure)
- Condition-aware animated SVG icon (clear, partly cloudy, cloudy, rain, snow, fog, storm)
- No API key required — powered by the free [Open-Meteo](https://open-meteo.com) API
- Clean, single-page interface built with vanilla HTML/CSS/JS

## Tech Stack

- **Backend:** Python, Flask, Requests
- **Frontend:** HTML, CSS, JavaScript (no frameworks)
- **Data source:** Open-Meteo Geocoding & Forecast APIs

## Project Structure

```
weather_app/
├── app.py              # Flask routes + Open-Meteo integration
├── requirements.txt    # Python dependencies
├── templates/
│   └── index.html      # Page markup
└── static/
    ├── style.css        # Styling and icon animations
    └── script.js        # Fetches weather data and updates the page
```

## Getting Started

1. **Clone the repository**

   ```bash
   git clone https://github.com/udayan0079/weather-log.git
   cd weather-log
   ```

2. **Create a virtual environment (recommended)**

   ```bash
   python -m venv venv
   venv\Scripts\activate      # Windows
   source venv/bin/activate   # macOS/Linux
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Run the app**

   ```bash
   python app.py
   ```

5. Open `http://127.0.0.1:5000` in your browser and search for a city.

## Possible Improvements

- Add a 5-day forecast view
- Remember the last searched city
- Add unit toggle (°C / °F)
- Deploy live (e.g. on Render or PythonAnywhere) and link the live demo here

## License

This project is open source and available for learning purposes.
