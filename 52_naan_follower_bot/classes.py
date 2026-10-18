import os

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
class InstaFollower:

    def __init__(self):
        self.chrome_options = webdriver.ChromeOptions()
        self.chrome_options.add_experimental_option("detach", True)
        self.driver = webdriver.Chrome(options=self.chrome_options)
        self.wait = WebDriverWait(self.driver, 5)

    def login(self):
        self.driver.get("https://app.100daysofpython.dev/services/share-a-naan/welcome")

        wait = WebDriverWait(self.driver, 5)

        gmail_input = self.driver.find_element(By.XPATH, "/html/body/div/aside/div/form/input[1]")
        gmail_input.send_keys(os.environ.get("gmail"))

        password_input = self.driver.find_element(By.XPATH, "/html/body/div/aside/div/form/input[2]")
        password_input.send_keys(os.environ.get("password"))

        login_button = self.driver.find_element(By.TAG_NAME, "button")
        login_button.click()

        dismiss_save = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "naan-popup-dismiss")))
        dismiss_save.click()

        dismiss_notifications = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button.naan-popup-dismiss")))
        dismiss_notifications.click()

    def find_followers_and_follow(self):
        search_button = self.wait.until(EC.element_to_be_clickable((By.CLASS_NAME,"naan-rail-item")))
        search_button.click()

        search_bar = self.wait.until(EC.presence_of_element_located((By.CLASS_NAME, "naan-search-input")))
        search_bar.send_keys("chefsteps")

        search_result = self.wait.until(EC.element_to_be_clickable((By.CLASS_NAME,"naan-search-row")))
        search_result.click()

        followers_button = self.wait.until(EC.element_to_be_clickable((By.CLASS_NAME,"naan-followers-link")))
        followers_button.click()

        self.driver.implicitly_wait(10)


        while True:
            should_continue = False
            followers = self.driver.find_elements(By.CLASS_NAME, "naan-follower-row")
            for follower in followers:
                self.driver.execute_script("arguments[0].scrollIntoView(true)",follower)
                follow_button= follower.find_element(By.TAG_NAME,"button")
                if follow_button.text == "Follow":
                    should_continue = True
                    follow_button.click()
            if should_continue is False:
                break





