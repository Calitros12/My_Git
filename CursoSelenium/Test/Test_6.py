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
nombre.send_keys(Keys.TAB + "Carlos@carlos.com" + Keys.TAB + "Direccion 1"+ Keys.TAB + "Direccion2" +Keys.TAB + Keys.ENTER)
driver.execute_script("window.scrollTo(0, 300)")
time.sleep(2)

driver.find_element(By.XPATH, "(//span[normalize-space()='Check Box'])[1]").click()
time.sleep(2)

driver.close()