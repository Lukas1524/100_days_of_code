from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import os
chrome_options = Options()
chrome_options.add_experimental_option("detach",True)

driver = webdriver.Chrome(options = chrome_options)
driver.get("https://appbrewery.github.io/fake-newsletter-signup/")

name_search = driver.find_element(By.NAME,value="fName")
name_search.send_keys("oliver")

last_name_search = driver.find_element(By.NAME,value="lName")
last_name_search.send_keys("max")

gmail_search = driver.find_element(By.NAME,value="email")
gmail_search.send_keys("coding4ever@gmail.com")


finish_button = driver.find_element(By.CLASS_NAME,"btn")
finish_button.click()