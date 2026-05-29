from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException, TimeoutException, ElementClickInterceptedException
import time
import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()
ACCOUNT_EMAIL = os.getenv("LINKED_IN_EMAIL")
ACCOUNT_PASSWORD = os.getenv("LINKED_IN_PASSWORD")
MY_PHONE_NUMBER = os.getenv("PHONE_NUMBER")

# Setup Chrome
chrome_options = webdriver.ChromeOptions()
chrome_options.add_experimental_option("detach", True)

driver = webdriver.Chrome(options=chrome_options)
driver.maximize_window()
wait = WebDriverWait(driver, 15)



# # Step 1: Login to LinkedIn

# Step 1 Login

driver.get(
    "https://www.linkedin.com/login"
)

input(
"Login manually completely and press Enter after reaching homepage..."
)

print("Continuing...")

# Step 2: Go to Easy Apply Job search page (customize search as needed)
driver.get("https://www.linkedin.com/jobs/search/?currentJobId=4238807808&distance=25&f_AL=true&geoId=103644278&keywords=sales%20and%20marketing&origin=JOB_SEARCH_PAGE_KEYWORD_HISTORY&refresh=true")
time.sleep(5)

# Step 3: Loop through job listings
job_listings = driver.find_elements(By.CLASS_NAME, "job-card-container--clickable")

for job in job_listings:
    try:
        job.click()
        time.sleep(2)

        try:
            easy_apply_btn = driver.find_element(By.XPATH, "//button[contains(@class, 'jobs-apply-button')]")
            easy_apply_btn.click()
            time.sleep(2)
        except NoSuchElementException:
            print("No Easy Apply button — skipping")
            continue

        # Try to enter phone number if the field is empty
        try:
            phone_input = driver.find_element(By.XPATH, "//input[contains(@id, 'phoneNumber')]")
            if phone_input.get_attribute("value") == "":
                phone_input.send_keys(MY_PHONE_NUMBER)
                print("📱 Phone number entered")
        except NoSuchElementException:
            print("No phone number field — proceeding anyway (for demo)")

        # Try to find and click submit button
        try:
            submit_btn = driver.find_element(By.XPATH, "//button[@aria-label='Submit application']")
            submit_btn.click()
            print("Application submitted successfully!\n")
        except NoSuchElementException:
            print("Complex application detected — skipping")
            try:
                close_btn = driver.find_element(By.XPATH, "//button[@aria-label='Dismiss']")
                close_btn.click()
                time.sleep(1)
                discard_btn = driver.find_element(By.XPATH, "//button[@data-control-name='discard_application_confirm_btn']")
                discard_btn.click()
                print("Discarded incomplete application\n")
            except:
                pass
            continue

        time.sleep(2)

    except ElementClickInterceptedException:
        print("Job click intercepted — trying to scroll and retry")
        driver.execute_script("arguments[0].scrollIntoView();", job)
        time.sleep(1)
        continue

    except Exception as e:
        print(f"Error with job: {e}")
        continue

#Close browser after demo (optional)
driver.quit()
