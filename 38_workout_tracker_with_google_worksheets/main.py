import requests
import os
from datetime import datetime
api_key = os.environ.get("udemy_key")
api_id = os.environ.get("udemy_id")
GENDER = "male"
WEIGHT_KG = 75
HEIGHT_CM = 180
AGE = 16
url = "https://app.100daysofpython.dev"

headers = {
    "x-app-id":api_id,
    "x-app-key": api_key
}
final_url = f"{url}/v1/nutrition/natural/exercise"
user_input = input("Enter the action you were doing: ")
action_taken = {
    "query": user_input,
    "gender": GENDER,
    "weight_kg": WEIGHT_KG,
    "height_cm": HEIGHT_CM,
    "age": AGE
}
response = requests.post(url= final_url,json=action_taken,headers = headers)
response = response.json()
calories = response["exercises"][0]["nf_calories"]
duration = response["exercises"][0]["duration_min"]
activity = response["exercises"][0]["user_input"].split()
activity = activity[0]



api = os.environ.get("stein_api")

json = {
    "limit":5,
    "offset":0
}
response = requests.get(url = api,json = json)

response = response.json()


current_time = datetime.now()

json = [{
    "Date": current_time.strftime("%d/%m/%Y"),
    "Time":current_time.strftime("%H:%M:%S"),
    "Exercise":activity,
    "Duration":duration,
    "Calories":calories
}]
adding_value = requests.post(url = api,json = json)
