from selenium import webdriver
from selenium.webdriver.common.by  import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from selenium.common.exceptions import TimeoutException
import time


# Configuración de Chrome con la extensión AdBlock
options = Options()
options.add_extension("C:/Users/Lenovo/Documents/Proyecto_Selenium/CursoSelenium/adblock.crx")

# Inicializa el navegador con la extensión cargada
driver = webdriver.Chrome(options=options)

#driver = webdriver.Chrome()  # Usa 'Chrome' con mayúscula
#driver = webdriver.Firefox()  # Usa 'Chrome' con mayúscula

driver.get("https://demoqa.com/")
driver.maximize_window()
time.sleep(2)

#Obteniendo todos los links de la pagina
links = driver.find_elements(By.TAG_NAME,"a")
print("El numero de Links es: ", len(links))
for num_links in links:
    print(num_links.text)
driver.execute_script("window.scrollTo(0, 600)")
time.sleep(2)
driver.find_element(By.XPATH, "//div[normalize-space()='Alerts, Frame & Windows']").click()
time.sleep(5)
driver.find_element(By.LINK_TEXT, "Frames").click()
time.sleep(5)
driver.execute_script("window.scrollTo(0, 200)")
time.sleep(5)


"""
try:
    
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

except TimeoutException as ex:
    print(ex.msg)
    print("El elemento no existe")
# Selecciona la opción "Mexico" por texto visible
"""
time.sleep(2)
driver.close()