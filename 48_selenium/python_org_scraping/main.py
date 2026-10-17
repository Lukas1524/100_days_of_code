from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://python.org/")

all_tags = driver.find_elements(By.CSS_SELECTOR, "ul.menu li")
events_list = []

for tag in all_tags[88:93]:
    action_list = tag.text.split("\n")
    if len(action_list) >= 2:
        event_dict = {
            "time": action_list[0],
            "action": action_list[1]
        }
        events_list.append(event_dict)

print(events_list)
driver.quit()