import json
import requests

city_name = input('Enter the city name: ')

api_key = '43eafcba30c0654ca613ad9b3f8c1e03'


api_url = f'https://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={api_key}&units=metric'

try:
    get_info = requests.get(api_url)

    data = get_info.json()
    preety=json.dumps(data,indent=4)
    print(preety)

    d=data["weather"][0]["description"]
    t=data["main"]["temp"]
    print(f'the cloud descis:  {d}   temperature:  {t}')
except Exception as e:
    print("enter valid place:",e)



