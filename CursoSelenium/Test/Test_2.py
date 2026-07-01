from selenium import webdriver
from selenium.webdriver.common.by  import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
import time

driver = webdriver.Chrome()  # Usa 'Chrome' con mayúscula
#driver = webdriver.Firefox()  # Usa 'Chrome' con mayúscula

driver.get("https://demoqa.com/text-box")
driver.maximize_window()
time.sleep(2)

nombre = driver.find_element(By.ID, "userName")
nombre.send_keys("Carlos")
time.sleep(1)
driver.find_element(By.ID,"userEmail").send_keys("correo@gmail.com")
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
time.sleep(1)
driver = webdriver.Chrome()  # Usa 'Chrome' con mayúscula
driver.get("https://practice.expandtesting.com/dropdown?utm_source=copilot.com")
driver.maximize_window()
driver.implicitly_wait(10)
t=1
time.sleep(t)
driver.execute_script("window.scrollTo(0, 500)")
# Espera hasta que el checkbox con value='hombre' sea clickeable

time.sleep(1)

country_dropdown = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.ID, "country")))
# Localiza el dropdown de Country Selection
#country_dropdown = driver.find_element(By.ID, "country")

# Convierte el elemento en un objeto Select
select_country = Select(country_dropdown)

# Selecciona la opción "Mexico" por texto visible
select_country.select_by_visible_text("Mexico")
time.sleep(1)
select_country.select_by_visible_text("Chile")
time.sleep(1)
select_country.select_by_visible_text("Colombia")
time.sleep(3)
# Selecciona la opción "Albania" por index
select_country.select_by_index(3)
time.sleep(1)
select_country.select_by_index(4)
time.sleep(1)
select_country.select_by_index(5)
time.sleep(1)
# Selecciona la opción "Brazil" por valor
select_country.select_by_value("BR")
time.sleep(1)
select_country.select_by_value("FR")
time.sleep(1)



time.sleep(t)
driver.close()