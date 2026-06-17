from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import time

mobile_emulation = {"deviceName": "iPhone 12 Pro"}

options = Options()
options.add_experimental_option("mobileEmulation", mobile_emulation)

driver = webdriver.Chrome(options=options)

driver.get("https://example.com")

print("Mobile page opened")

time.sleep(3)

assert "Example" in driver.title

print("TEST PASSED")

driver.quit()