from selenium import webdriver
from selenium.webdriver.common.by  import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from selenium.common.exceptions import TimeoutException
import time

driver = webdriver.Chrome()  # Usa 'Chrome' con mayúscula
#driver = webdriver.Firefox()  # Usa 'Chrome' con mayúscula
t=1
driver.get("https://pixabay.com/es/")
driver.maximize_window()
driver.implicitly_wait(10)
#time.sleep(t)
driver.execute_script("window.scrollTo(0, 500)")
# Espera hasta que el checkbox con value='hombre' sea clickeable
time.sleep(3)

# Localiza el dropdown de Country Selection
try:
    Buscar = WebDriverWait(driver, 10).until(EC.visibility_of_element_located((By.XPATH, "//a[@class='button--af32y tonal--Q6v69 light--yqIMf center--aZtxo']")))
    #Buscar = driver.find_element(By.XPATH("//a[@class='button--af32y tonal--Q6v69 light--yqIMf center--aZtxo']"))
    ir= driver.execute_script("arguments[0].scrollIntoView();", Buscar)
    time.sleep(3)
    
except TimeoutException as ex:
    print(ex.msg)
    print("El elemento no existe")


# Selecciona la opción "Mexico" por texto visible

time.sleep(1)
driver.close()