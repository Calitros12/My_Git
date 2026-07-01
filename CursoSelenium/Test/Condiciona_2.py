from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()
driver.get("https://demoqa.com/text-box")
driver.maximize_window()

btn = driver.find_element(By.XPATH, "//button[@id='submit']")
print(btn.is_enabled())

if (btn.is_enabled()==True):
    print("Puedes dar click")
else:
    print("No puedes dar click")




time.sleep(2)
driver.close()
