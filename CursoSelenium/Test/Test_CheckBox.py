from selenium import webdriver
from selenium.webdriver.common.by  import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()  # Usa 'Chrome' con mayúscula
#driver = webdriver.Firefox()  # Usa 'Chrome' con mayúscula
t=3
driver.get("file:/C:/Users/Lenovo/Documents/Web/old/index2.html")
driver.maximize_window()
driver.implicitly_wait(10)
time.sleep(t)
driver.execute_script("window.scrollTo(0, 500)")
# Espera hasta que el checkbox con value='hombre' sea clickeable
btn_hombre = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, "//input[@value='hombre']"))
)
btn_hombre.click()
time.sleep(t)

btn_mujer = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, "//input[@value='Mujer']"))
)
btn_mujer.click()
time.sleep(t)

btn_nada = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, "//input[@value='Nada']"))
)
btn_nada.click()
time.sleep(t)


driver.close()









