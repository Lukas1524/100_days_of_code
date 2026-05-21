import requests
from twilio.rest import Client
import os
account_sid = os.environ.get("account_sid")
auth_token = os.environ.get("auth_token")
phone_num = os.environ.get("phone_num")
appid = os.environ.get("appid")

latitude = 36.7203
longitude = -4.4214

weather_params = {
    'lat' : latitude,
    'lon': longitude,
    'appid': appid,
    'cnt':4
}
my_api = requests.get(url =f'https://api.openweathermap.org/data/2.5/forecast',params = weather_params)
my_api.raise_for_status()
response = my_api.json()

weather_3_hour = response['list'][0]['weather'][0]['id']
weather_6_hour = response['list'][1]['weather'][0]['id']
weather_9_hour = response['list'][2]['weather'][0]['id']
weather_12_hour = response['list'][3]['weather'][0]['id']

client = Client(account_sid, auth_token)
try:
    if weather_3_hour > 700 and weather_6_hour > 700 and weather_9_hour > 700 and weather_12_hour > 700:
        message = client.messages.create(
            body="It should not rain in the next 12 hours so you will not need an umbrella",
            from_="whatsapp:+14155238886",
            to=f"whatsapp:{phone_num}"
        )
    else:
        message = client.messages.create(
            body="It should rain in the next 12 hours so do not forget to bring your umbrella",
            from_="whatsapp:+14155238886",
            to=f"whatsapp:{phone_num}"
        )
except Exception as e:
    print(f"An error occurred, {e}, please try again later.")
