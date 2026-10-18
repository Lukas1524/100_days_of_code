import os
from selenium import  webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import NoSuchElementException,ElementClickInterceptedException
from time import sleep


chrome_options = webdriver.ChromeOptions()

chrome_options.add_experimental_option("detach",True)
driver = webdriver.Chrome(options = chrome_options)

driver.get("https://app.100daysofpython.dev/services/tindog/u/J35ENW5zAEc6KV9GtHF9TgFSf4pB3Rrl")
wait = WebDriverWait(driver,10)

login_button = driver.find_element(By.CLASS_NAME,"btn-tindog-login")
login_button.click()

main_window = driver.current_window_handle
driver.implicitly_wait(3)
facebook_login = driver.find_element(By.XPATH,'/html/body/div[1]/div/div/div/button[1]')
facebook_login.click()

wait.until(EC.number_of_windows_to_be(2))
for window in driver.window_handles:
    if window != main_window:
        driver.switch_to.window(window)

        email_bar = driver.find_element(By.ID,"email")
        email_bar.send_keys(os.environ.get("gmail"))

        password_bar = driver.find_element(By.ID,"pass")
        password_bar.send_keys(os.environ.get("password"))

        submit_button = driver.find_element(By.TAG_NAME,"button")
        submit_button.click()
        driver.switch_to.window(main_window)

sleep(3)
allow_destination = driver.find_element(By.CLASS_NAME, "btn-primary")
allow_destination.click()

sleep(3)
notifications_decline = driver.find_element(By.CLASS_NAME, "btn-secondary")
notifications_decline.click()

sleep(3)
cookies_accept = driver.find_element(By.XPATH,'/html/body/main/div/div/form/button')
cookies_accept.click()

for i in range(20):
    try:
        like_button = driver.find_element(By.CLASS_NAME, "btn-like")
        driver.execute_script("arguments[0].click();", like_button)

    except ElementClickInterceptedException:
        try:
            go_back_button = driver.find_element(By.CLASS_NAME,"match-popup-link")
            driver.execute_script("arguments[0].click();",go_back_button)
            sleep(1)
        except NoSuchElementException:
            pass


    except NoSuchElementException:
        sleep(2)
