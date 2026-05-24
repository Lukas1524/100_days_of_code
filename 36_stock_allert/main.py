import requests
from twilio.rest import Client
import os

api_key = os.environ.get("api_key")
phone_num = os.environ.get("phone_num")

parameters = {
    'apikey':api_key,
    "symbol":"TSLA",
    "interval":"1day"
}

api = requests.get(url = f'https://api.twelvedata.com/time_series',params = parameters)
actual_api = api.json()

opening_value = float(actual_api["values"][0]["open"])
closing_value = float(actual_api["values"][0]["close"])

percentage_change = (closing_value / opening_value) - 1

def check_percentage():
    if percentage_change > 0.05:
        inform_user_to_check('raise',"buy more")
    elif percentage_change < -0.05:
        inform_user_to_check("drop","sell it or keep it")
    else:
        inform_user()


news_api = os.environ.get("news_api")
news_params = {
    "apiKey":news_api,
    "q":"Tesla",
    "language":"en",
    "sortBy":"publishedAt"

}

articles = []
news = requests.get(url = "https://newsapi.org/v2/everything",params = news_params).json()
for i in range(3):
    articles.append(f"{i + 1}. {news["articles"][i]["title"]}\nurl:{news["articles"][i]["url"]}")


account_sid = os.environ.get("account_sid")
auth_token = os.environ.get("auth_token")
client = Client(account_sid,auth_token)

def inform_user_to_check(change_status,action):
    message = client.messages.create(
        body=f"The Tesla had a {change_status} of {round(percentage_change * 100,2)}%,here are some news you could read and "
             f"decide whether to {action}.\n{articles[0]}\n{articles[1]}\n{articles[2]}",
        from_="whatsapp:+14155238886",
        to=f"whatsapp:{phone_num}"
    )
def inform_user():
    tesla_website = "ir.tesla.com"
    message = client.messages.create(
        body=f"Until now,There hasn't been any significant change in the stocks of Tesla,however if you want to "
             f"check you can go to {tesla_website}",
        from_="whatsapp:+14155238886",
        to=f"whatsapp:{phone_num}"
    )

check_percentage()




