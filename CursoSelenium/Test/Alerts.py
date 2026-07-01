from selenium import webdriver
from selenium.webdriver.common.by  import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from selenium.common.exceptions import TimeoutException
import time


driver = webdriver.Chrome()  # Usa 'Chrome' con mayúscula
#driver = webdriver.Firefox()  # Usa 'Chrome' con mayúscula

driver.get("https://the-internet.herokuapp.com/javascript_alerts")
driver.maximize_window()


driver.find_element(By.XPATH,"//button[@onclick='jsAlert()']").click()

time.sleep(2)
driver.switch_to.alert.accept()

time.sleep(2)
driver.find_element(By.XPATH,"//button[@onclick='jsAlert()']").click()
time.sleep(2)
driver.switch_to.alert.dismiss()

# con try catch
"""
driver.find_element(By.XPATH,"//button[@onclick='jsAlert()']").click()
try:
    buscar = WebDriverWait(driver, 5).until(EC.element_to_be_clickable((By.XPATH,"//p[@id='result']")))
    buscar= driver.find_element(By.XPATH("//p[@id='result']")).click()
    time.sleep(2)
except TimeoutException as ex:
    print(ex.msg)
    print("El elemento no esta disponible")   
"""

time.sleep(4)
driver.close()