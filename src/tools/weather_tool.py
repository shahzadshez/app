import requests

def get_weather_info(city:str):
    url = f"https://wttr.in/{city.lower()}?format=%C+%t"
    print(f"Fetching weather information for {city}...")
    response =requests.get(url)
    print(f"Response status code: {response.status_code}")
    if response.status_code == 200: 
        # data = response.json()
        return response.text
    return "Something went wrong"
