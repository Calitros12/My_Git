from selenium import webdriver
from selenium.webdriver.common.by  import By
from selenium.webdriver.common.keys import Keys
import time

driver = webdriver.Chrome()  # Usa 'Chrome' con mayúscula
#driver = webdriver.Firefox()  # Usa 'Chrome' con mayúscula

driver.get("file:/C:/Users/Lenovo/Documents/Web/index.html")
driver.maximize_window()
time.sleep(3)
driver.find_element(By.XPATH, "/html/body/ul/li[2]/a").click()


driver.implicitly_wait(10)
t=3



time.sleep(t)
driver.close()