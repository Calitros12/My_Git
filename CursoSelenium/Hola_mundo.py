from selenium import webdriver
from selenium.webdriver.common.keys import Keys
import time

#driver = webdriver.Chrome()  # Usa 'Chrome' con mayúscula
driver = webdriver.Firefox()  # Usa 'Chrome' con mayúscula
driver.get("https://demoqa.com/text-box")
print("Bienvenido a selenium")
print(driver.title)

driver.close()