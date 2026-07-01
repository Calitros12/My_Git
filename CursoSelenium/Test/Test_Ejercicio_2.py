from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.keys import Keys
import time
import time

# Configuración de Chrome con la extensión AdBlock
options = Options()
options.add_extension("C:/Users/Lenovo/Documents/Proyecto_Selenium/CursoSelenium/adblock.crx")

# Inicializa el navegador con la extensión cargada
driver = webdriver.Chrome(options=options)

# Abre la página de prueba
driver.get("https://practice.expandtesting.com/register")
driver.maximize_window()

time.sleep(2)
driver.execute_script("window.scrollTo(0, 700)")
time.sleep(2)
# Campo Username
nombre = driver.find_element(By.ID, "username")
nombre.send_keys("Carlos")
time.sleep(2)
nombre.send_keys(Keys.TAB + "12345" + Keys.TAB + "12345"+ Keys.ENTER)
#nombre.send_keys("Carlos" + Keys.TAB+"Salazar")

print("✅ Entró a la página y escribió en el campo Username con AdBlock activo")

time.sleep(10)
driver.quit()
