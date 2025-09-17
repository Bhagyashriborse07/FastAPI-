from fastapi import FastAPI

app = FastAPI()

weather_data = {
    "Mumbai": {"temp": 30, "condition": "Sunny"},
    "Delhi": {"temp": 25, "condition": "Cloudy"},
    "Pune": {"temp": 28, "condition": "Rainy"}
}

@app.get("/weather/{city}")
def get_weather(city: str):
    if city in weather_data:
        return weather_data[city]
    return {"error": "City not found"}
