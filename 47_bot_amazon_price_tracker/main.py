from bs4 import BeautifulSoup
import requests
import smtplib
import os
from fake_useragent import UserAgent

ua = UserAgent()
headers = {
    "User-Agent":ua.chrome,
    "Accept-Language":"en-GB"
}

URL = "https://www.amazon.com/dp/B01NBKTPTS?th=1"

response = requests.get(url = URL,headers = headers)
html = response.text

soup = BeautifulSoup(html,"html.parser")
price_tags = soup.select_one("div.apex-core-price-identifier span.a-price span.a-offscreen")
whole_price = price_tags
price_int = soup.find("span",class_="a-price-whole").text
print(price_int)
actual_int = ""
for num in  price_int:
    if num == "," or num == ".":
        pass
    else:
        actual_int += num
actual_int = int(actual_int)
print(type(actual_int))



SENDER = os.environ.get("SENDER")
RECEIVER = os.environ.get("RECEIVER")
PASSWORD = os.environ.get("PASSWORD")
with smtplib.SMTP("smtp.gmail.com",587) as connection:
    try:
        if actual_int < 3000:
            connection.starttls()
            connection.login(user=SENDER, password=PASSWORD)
            connection.sendmail(from_addr=SENDER, to_addrs=RECEIVER, msg=f'There is a discount on your instant pot. Buy now!')
    except Exception:
        print("An error occured.Please try again later.")