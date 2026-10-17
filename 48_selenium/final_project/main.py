from datetime import datetime
import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

chrome_options = Options()
chrome_options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=chrome_options)
driver.get("https://ozh.github.io/cookieclicker/")
driver.implicitly_wait(10)


settings = driver.find_element(By.ID, value="langSelect-EN")
settings.click()
driver.implicitly_wait(10)

interval = 5
endtime = time.time() + interval
current_time = datetime.now()

print("Bot běží...")

while True:
  try:
    cookie1 = driver.find_element(By.ID, value="bigCookie")
    cookie1.click()
    if time.time() > endtime:
      try:
        buttons = driver.find_elements(By.CLASS_NAME, value="enabled")
        if buttons:
          buttons[-1].click()
      except Exception:
        pass

      endtime = time.time() + interval

  except Exception:
    pass