import requests
from datetime import datetime
import smtplib
import time


MY_LAT = 36.721275
MY_LNG = -4.421399

parameters = {
    'lat':MY_LAT,
    'lng':MY_LNG,
    'formatted':0
}

SENDER= "sender@example.com"
MY_PASSWORD = "app_password_here"
RECEIVER = "recipient@example.com"

response = requests.get(url='https://api.sunrise-sunset.org/json',params=parameters)
response.raise_for_status()
data = response.json()
sunrise = data['results']['sunrise'].split('T')[1].split(':')[0] + 2
sunset = data['results']['sunset'].split('T')[1].split(':')[0] + 2
def send_mail(message):
    with smtplib.SMTP('smtp.gmail.com',587) as connection:
        connection.starttls()
        connection.login(user = SENDER,password = MY_PASSWORD)
        connection.sendmail(from_addr=SENDER,to_addrs=RECEIVER,msg = f'Subject: ISS tracker\n\n{message}')

tracker_not_seen = True
while True:
    current_time = datetime.now()
    hour = current_time.hour

    response_1 = requests.get(url='http://api.open-notify.org/iss-now.json')
    response_1.raise_for_status()
    data = response_1.json()
    iss_latitude = float(data["iss_position"]["latitude"])
    iss_longitude = float(data["iss_position"]["longitude"])
    if (hour >= int(sunset) or hour < int(sunrise)) and (MY_LAT -5 < iss_latitude < MY_LAT + 5 and MY_LNG -5 < iss_longitude < MY_LNG + 5):
        print(iss_longitude,iss_latitude)
        send_mail(message = 'Look up!The ISS ir right above your head! ')
    else:
        if tracker_not_seen is True:
            send_mail(message='Unfortunely,the ISS is not above your head right now.')
            tracker_not_seen = False
        else:
            pass
    time.sleep(60)