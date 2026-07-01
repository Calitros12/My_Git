from selenium import webdriver
from selenium.webdriver.common.by  import By
from selenium.webdriver.common.keys import Keys
import time

driver = webdriver.Chrome()  # Usa 'Chrome' con mayúscula
#driver = webdriver.Firefox()  # Usa 'Chrome' con mayúscula

driver.get("https://demoqa.com/text-box")
driver.maximize_window()
driver.implicitly_wait(15)
t=1
time.sleep(t)

nombre = driver.find_element(By.XPATH,"//*[@id='userName']")
nombre.send_keys("Carlos")
time.sleep(t)
driver.find_element(By.XPATH,"//input[@id='userEmail']").send_keys("correo@email.com")
time.sleep(t)
driver.find_element(By.XPATH,"//*[@id='currentAddress']").send_keys("Direccion 1")
time.sleep(t)
driver.find_element(By.XPATH,"//*[@id='permanentAddress']").send_keys("Direccion 2")
time.sleep(t)

driver.execute_script("window.scrollTo(0,500)")
time.sleep(t)

driver.find_element(By.XPATH,"//*[@id='submit']").click()
time.sleep(3)


driver.close()