from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.keys import Keys
import time
chrome_options = Options()
chrome_options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=chrome_options)
driver.get("https://en.wikipedia.org/wiki/Main_Page")

# id = driver.find_element(By.ID,"mwDQ")
# articles = id.find_element(By.CSS_SELECTOR,"span")
# articles.click()

search = driver.find_element(By.ID,"p-search")
button = search.find_element(By.CSS_SELECTOR,"a span.vector-icon")
time.sleep(2)
button.click()
time.sleep(2)
search = driver.find_element(By.CLASS_NAME,"cdx-text-input__input")
search.send_keys("python",Keys.ENTER)
