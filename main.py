import requests
from config import API_KEY


def get_weather(city):

    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

    response = requests.get(url)

    if response.status_code != 200:
        return None

    data = response.json()

    temp = data["main"]["temp"]
    humidity = data["main"]["humidity"]
    feels_like = data["main"]["feels_like"]

    return temp, humidity, feels_like


def display_weather(city, temp, humidity, feels_like):

    print("\nWeather Report")
    print("--------------")
    print("City:", city)
    print("Temperature:", temp, "°C")
    print("Humidity:", humidity, "%")
    print("Feels Like:", feels_like, "°C")


def main():

    city = input("Enter city name: ")

    result = get_weather(city)

    if result is None:
        print("City not found.")
        return

    temp, humidity, feels_like = result

    display_weather(city, temp, humidity, feels_like)


main()