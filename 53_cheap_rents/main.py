import requests
from bs4 import BeautifulSoup
from selenium import webdriver
from selenium.webdriver.common.by import By

response = requests.get("https://appbrewery.github.io/Zillow-Clone/")

soup = BeautifulSoup(response.text,"html.parser")
prices = soup.find_all("span",class_="PropertyCardWrapper__StyledPriceLine")
adresses = soup.find_all("address")
a_tags = soup.find_all("a",class_="StyledPropertyCardDataArea-anchor")
urls = [a.get("href") for a in a_tags]

chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)
driver = webdriver.Chrome(options=chrome_options)
driver.get("https://docs.google.com/forms/d/e/1FAIpQLSewRHrdjnPJQJJx5PVrOlkxdCkUNtimoutNA0x27QqKIJ2HeA/viewform?usp=header")


for price,adress,url in zip(prices,adresses,urls):
    bar_input_fields = driver.find_elements(By.CLASS_NAME, "whsOnd")
    bar_input_fields[0].send_keys(adress.text)
    bar_input_fields[1].send_keys(price.text)
    bar_input_fields[2].send_keys(url)
    submit_button = driver.find_element(By.CLASS_NAME,"NPEfkd")
    submit_button.click()
    driver.implicitly_wait(2)

    div = driver.find_element(By.CLASS_NAME, "c2gzEf")
    go_back = div.find_element(By.TAG_NAME, "a")
    go_back.click()


