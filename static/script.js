const form = document.getElementById("search-form");
const input = document.getElementById("city-input");
const errorMessage = document.getElementById("error-message");
const iconStage = document.getElementById("icon");

const WIND_DIRECTIONS = [
  "N", "NNE", "NE", "ENE", "E", "ESE", "SE", "SSE",
  "S", "SSW", "SW", "WSW", "W", "WNW", "NW", "NNW",
];

function directionLabel(degrees) {
  if (degrees === null || degrees === undefined) return "—";
  const index = Math.round(degrees / 22.5) % 16;
  return WIND_DIRECTIONS[index];
}

function formatTime(isoString) {
  if (!isoString) return "—";
  const date = new Date(isoString);
  return date.toLocaleTimeString([], { hour: "2-digit", minute: "2-digit" });
}

async function fetchWeather(city) {
  errorMessage.textContent = "";

  try {
    const response = await fetch(`/api/weather?city=${encodeURIComponent(city)}`);
    const data = await response.json();

    if (!response.ok) {
      errorMessage.textContent = data.error || "Something went wrong.";
      return;
    }

    document.getElementById("location").textContent = data.location;
    document.getElementById("temperature").textContent = `${data.temperature}°C`;
    document.getElementById("condition").textContent = data.condition;
    document.getElementById("wind").textContent =
      `${data.wind_speed} km/h ${directionLabel(data.wind_direction)}`;
    document.getElementById("humidity").textContent = `${data.humidity}%`;
    document.getElementById("pressure").textContent = `${data.pressure} hPa`;
    document.getElementById("feels-like").textContent = `${data.feels_like}°C`;
    document.getElementById("report-time").textContent = formatTime(data.time);

    iconStage.dataset.icon = data.icon;
  } catch (err) {
    errorMessage.textContent = "Could not reach the weather service. Check your connection.";
  }
}

form.addEventListener("submit", (event) => {
  event.preventDefault();
  const city = input.value.trim();
  if (city) {
    fetchWeather(city);
  }
});
