from selenium import webdriver
from selenium.webdriver.common.by import By
import os
import re
import time




user_data_dir = os.path.join(os.getcwd(), "chrome_profile")
chrome_options = webdriver.ChromeOptions()

chrome_options.add_experimental_option("detach",True)
chrome_options.add_argument(f"--user-data-dir={user_data_dir}")
chrome_options.add_experimental_option("prefs",{
    "credential_enable_service":False,
    "profile.password_manager_enabled": False,
    "profile.password_manager_leak_detection": False
})
driver = webdriver.Chrome(options = chrome_options)

driver.get("https://appbrewery.github.io/gym/")

driver.implicitly_wait(10)
def retry(func,retries,description):
    for i in range(1,retries + 1):
        print(f"Trying to {description} {i}/7")
        func()
        try:
            failed_request = driver.find_element(By.ID, "error-message")
            if failed_request.is_displayed():
                    print(f"Failed to {description}")

        except Exception:
            print(f"Successful {description}")
            return True
    print(f"Failed to {description},please try it later")
    return False

def login():
    ACCOUNT_EMAIL = os.environ.get("ACCOUNT_EMAIL")
    ACCOUNT_PASSWORD = os.environ.get("ACCOUNT_PASSWORD")

    login_button = driver.find_element(By.ID, "login-button")
    login_button.click()

    driver.implicitly_wait(10)

    email_bar = driver.find_element(By.ID, "email-input")
    email_bar.clear()
    email_bar.send_keys(ACCOUNT_EMAIL)

    password_bar = driver.find_element(By.ID, "password-input")
    password_bar.clear()
    password_bar.send_keys(ACCOUNT_PASSWORD)

    submit_button = driver.find_element(By.ID, "submit-button")
    submit_button.click()

    driver.implicitly_wait(10)


def retry_click(button,retries,error,i):
    print(f"Trying to click on button {i}/7")
    status = click_button(button,error)
    if status:
        print("Successfully clicked button")


def click_button(button,error):
    button.click()
    if error.is_displayed():
        return False
    else:
        return True


def book_class():
    class_cards = driver.find_elements(By.CSS_SELECTOR, "div[id^='class-card-']")
    global booked_classes,joined_waitlist,already_booked,tue_classes,new_waitlists,new_bookings
    booked_classes = 0
    joined_waitlist = 0
    already_booked = 0
    tue_classes = 0

    new_bookings = []
    new_waitlists = []
    for card in class_cards:
        day_group = card.find_element(By.XPATH, "./ancestor::div[contains(@id, 'day-group-')]")
        activity_name = card.find_element(By.TAG_NAME,"h3").text
        current_date = day_group.find_element(By.TAG_NAME,"h2").text
        pattern_days = r"\b(Tomorrow|Today|(|))\b"
        date = re.sub(pattern_days,"",current_date).strip()
        if "Tue" in  current_date or "Thu" in  current_date:
            card_time = card.find_element(By.CSS_SELECTOR,"p[id^='class-time-']").text
            card_spot = card.find_element(By.CSS_SELECTOR,"p[id^='class-availability-']").text
            card_spot = card_spot.split(":")[1]
            card_spot = card_spot.split("/")[0]
            card_spot = int(card_spot.strip())
            if "PM" in card_time and "6" in card_time:
                tue_classes += 1
                card_button = card.find_element(By.TAG_NAME,"button")
                if card_button.text == "Booked":
                    already_booked += 1
                    print(f"{activity_name} already Booked on {date}")
                elif card_button.text == "Waitlisted":
                    already_booked += 1
                    print(f"{activity_name} already waitlisted for {date}")
                elif card_button.text == "Join Waitlist":
                    card_button.click()
                    for i in range(1,8):
                        try:
                            error = card.find_element(By.CLASS_NAME, "ClassCard_errorMessage__Xwjwz")
                            if error.is_displayed():
                                retry_click(card_button, 7, error,i)
                        except Exception:
                            print("Succesfully clicked the button")
                            break
                    joined_waitlist += 1
                    already_booked += 1
                    print(f"✔️ Joining waitlist for {activity_name} on {date}")
                    new_waitlists.append(f"✔️ Joining waitlist for {activity_name} on {date}")
                else:
                    card_button.click()
                    for i in range(1,8):
                        try:
                            error = card.find_element(By.CLASS_NAME, "ClassCard_errorMessage__Xwjwz")
                            if error.is_displayed():
                                retry_click(card_button, 7, error,i)
                        except Exception:
                            print("Succesfully clicked the button")
                            break
                    booked_classes += 1
                    already_booked += 1
                    print(f"✔️ Booking {activity_name} on {date}")
                    new_bookings.append(f"✔️ Booking {activity_name} on {date}")


def get_my_bookings():
    print("----BOOKING SUMMARY-----")
    print(f"Classes booked:{booked_classes}")
    print(f"Waitlists joined:{joined_waitlist}")
    print(f"Already booked/waitlisted:{already_booked}")
    print(f"Total Tuesday 6pm classes processed:{tue_classes}")
    print("-----DETAILED CLASS LIST-----")
    if len(new_waitlists) == 0 and len(new_bookings) == 0:
        print("No new bookings have been made")
    else:
        for waitlist in new_waitlists:
            print(f"[New Waitlist] {waitlist}")
        for booking in new_bookings:
            print(f"[New Booking] {booking}")

    my_bookings_button = driver.find_element(By.ID, "my-bookings-link")
    my_bookings_button.click()
    time.sleep(3)

    all_confirmed_cards = driver.find_elements(By.CLASS_NAME, "MyBookings_bookingDetails__QG0l_")
    length = len(all_confirmed_cards)
    print("\n")
    print("----- VERIFYING ON MY BOOKINGS PAGE -----")
    for card in all_confirmed_cards:
        date = card.find_element(By.TAG_NAME, "p")
        activity = card.find_element(By.TAG_NAME, "h3")
        print(f"✔️ Verified:{activity.text} on {date.text.split(':')[1]} PM")
    print("\n")
    print("----- VERIFICATION RESULT -----")
    print(f"expected:{already_booked}")
    print(f"found:{length}")
    if length == already_booked:
        print("✅SUCCESS: All bookings verified")
    else:
        print("❌MISMATCH: The bookings amount is not correct")
    #
    # driver.quit()
status = retry(login,retries=7,description="login")
if status:
    time.sleep(5)
    book_class()
    get_my_bookings()
