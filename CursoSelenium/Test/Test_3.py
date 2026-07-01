from selenium import webdriver
from selenium.webdriver.common.by  import By
from selenium.webdriver.common.keys import Keys
import time

driver = webdriver.Chrome()  # Usa 'Chrome' con mayúscula
#driver = webdriver.Firefox()  # Usa 'Chrome' con mayúscula

driver.get("https://demoqa.com/text-box")
driver.maximize_window()
time.sleep(2)

nombre = driver.find_element(By.XPATH, "//input[@type='text' and @id='userName']")
nombre.send_keys("Carlos")
time.sleep(1)
driver.find_element(By.CSS_SELECTOR,"#userEmail").send_keys("carsalazarlo@hotmail.com")
time.sleep(1)
driver.find_element(By.ID,"currentAddress").send_keys("Direccion2")
time.sleep(1)
driver.find_element(By.ID,"permanentAddress").send_keys("Direccion3")
time.sleep(1)

driver.execute_script("window.scrollTo(0,500)")
time.sleep(1)

driver.find_element(By.ID,"submit").click()
time.sleep(1)


driver.close()