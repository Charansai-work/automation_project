
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# NOTE:
# Install ChromeDriver and make sure it matches your Chrome version.
# pip install selenium

driver = webdriver.Chrome()

try:
    # Open Indeed
    driver.get("https://in.indeed.com/")

    wait = WebDriverWait(driver, 10)

    # Search job keyword
    what = wait.until(
        EC.presence_of_element_located((By.ID, "text-input-what"))
    )
    what.send_keys("Python Developer")

    # Search location
    where = driver.find_element(By.ID, "text-input-where")
    where.clear()
    where.send_keys("Remote")

    # Submit search
    where.send_keys(Keys.RETURN)

    time.sleep(5)

    print("Job search automation completed successfully.")

finally:
    time.sleep(3)
    driver.quit()
