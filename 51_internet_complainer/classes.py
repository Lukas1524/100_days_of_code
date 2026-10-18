import os
from selenium import webdriver
from selenium.common import NoSuchElementException
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from time import sleep

class InternetSpeedTwitterBot:
    def __init__(self):
        self.down = None
        self.up = None
        self.chrome_options = webdriver.ChromeOptions()
        self.chrome_options.add_experimental_option("detach", True)
        self.driver = webdriver.Chrome(options=self.chrome_options)
        self.wait = WebDriverWait(self.driver, 600)


    def get_internet_speed(self):
        self.driver.get('https://www.speedtest.net/')
        sleep(15)
        try:
            accept_button = self.driver.find_element(By.ID, "onetrust-accept-btn-handler")
            accept_button.click()
        except NoSuchElementException:
            pass
        test_button = self.wait.until(EC.element_to_be_clickable((By.XPATH,'/html/body/div[1]/div/div[1]/div/div[2]/div[2]/div[2]/div/div/div[2]/div[2]/button')))
        test_button.click()

        div1 = self.wait.until(EC.presence_of_element_located((By.CSS_SELECTOR,"div.MuiBox-root")))
        div2 = self.wait.until(EC.presence_of_element_located((By.CLASS_NAME,"flex")))
        internet_down = "—"
        internet_up = "—"
        while internet_down == "—" or internet_up == "—":
            internet_down = div1.find_element(By.TAG_NAME,"h3").text
            internet_up = self.driver.find_elements(By.CSS_SELECTOR, "h3.font-mono.text-5xl")[1].text
            if internet_down != "—":
                self.down = internet_down
            if internet_up != "—":
                self.up = internet_up
        return float(self.down),float(self.up)


    def tweet_at_provider(self):
        EMAIL = os.environ.get("EMAIL")
        PASSWORD = os.environ.get("PASSWORD")
        self.driver.switch_to.new_window('tab')
        self.driver.get("https://app.100daysofpython.dev/services/y")

        wait = WebDriverWait(self.driver, 10)

        confirm_cookies = wait.until(EC.element_to_be_clickable((By.CLASS_NAME,"y-btn-primary")))
        confirm_cookies.click()

        login_with_google = wait.until(EC.element_to_be_clickable((By.CLASS_NAME,"y-login-link")))
        login_with_google.click()

        self.driver.implicitly_wait(10)

        email_bar = self.driver.find_element(By.ID,"email")
        email_bar.send_keys(EMAIL)

        password_bar = self.driver.find_element(By.ID, "password")
        password_bar.send_keys(PASSWORD)

        login_button = self.driver.find_element(By.TAG_NAME,"button")
        login_button.click()

        tweet_bar = wait.until(EC.presence_of_element_located((By.ID,"tweet-compose")))
        tweet_bar.send_keys(f"Why is my internet so slow? It has a downloading speed of {self.down} and uploading speed of {self.up}")

        post_button = wait.until(EC.element_to_be_clickable((By.ID,'post-btn')))
        post_button.click()