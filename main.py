#working drill#2 2nd quarter
from pyscript import display

weather_today = {
    "location" : "Manila",
    "temperature_c" : 32,
    "humidity" : 78,
    "condition" : "Sunny"
}

display(weather_today, target="output")

display(weather_today["temperature_c"], target="output")

weather_today["condition"] = "Cloudy"
keys = ['heat_index']
values = [38]