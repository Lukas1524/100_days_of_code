import requests
import os
from datetime import datetime
pixela_endpoint = "https://pixe.la/v1/users"
TOKEN = os.environ.get("pixela_token")
USERNAME = os.environ.get("pixela_username")
params = {
    "token": TOKEN,
    "username": USERNAME,
    "agreeTermsOfService":"yes",
    "notMinor": "yes"
}
# response = requests.post(url=pixela_endpoint,json = params)
# print(response.text)

graph_endpoint = f"{pixela_endpoint}/{USERNAME}/graphs"

graph_dict = {
    "id":"graph1",
    "name":"Coding tracker",
    "unit":"h",
    "type":"float",
    "color":"shibafu"

}

headers = {
    "X-USER-TOKEN":TOKEN
}
# graph_response = requests.post(url=graph_endpoint,json=graph_dict,headers =headers)
# print(graph_response.text)

action_to_take = input("would you like to add a pixel,update a pixel or delete a pixel? Pick 1,2 or 3:\n")

if action_to_take == "1":
    print("We are going to add a pixel")
    graph_endpoint = f"{pixela_endpoint}/lukas1765/graphs/graph1"
    date = datetime.now()
    current_date = date.strftime("%Y%m%d")
    json = {
        "date":current_date,
        "quantity":input("Enter the quantity of coding for this day in hours: ")
    }
    response = requests.post(url=graph_endpoint,json = json, headers = headers)
elif action_to_take == "2":
    print("We are going to update a pixel")
    date = datetime.now()
    current_date = date.strftime("%Y%m%d")
    json = {
        "date": current_date,
        "quantity": input("Enter the quantity of coding for this day in hours: ")
    }
    graph_endpoint = f"{pixela_endpoint}/{USERNAME}/graphs/graph1/{current_date}"
    response = requests.put(url = graph_endpoint,json = json,headers = headers)
else:
    print("We are going to delete a pixel")
    date = datetime.now()
    current_date = date.strftime("%Y%m%d")
    graph_endpoint = f"{pixela_endpoint}/{USERNAME}/graphs/graph1/{current_date}"
    response = requests.delete(url = graph_endpoint,headers= headers)

print("Click on this link to see your progress:https://pixe.la/v1/users/lukas1765/graphs/graph1.html")