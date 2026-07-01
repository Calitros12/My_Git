from selenium import webdriver
from selenium.webdriver.common.by  import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
import time

driver = webdriver.Chrome()  # Usa 'Chrome' con mayúscula
#driver = webdriver.Firefox()  # Usa 'Chrome' con mayúscula

driver.get("http://127.0.0.1:8000/inicio/")
driver.maximize_window()
time.sleep(2)
driver.execute_script("window.scrollTo(0,500)")
time.sleep(1)
driver.execute_script("window.scrollTo(0,1000)")
time.sleep(1)
driver.execute_script("window.scrollTo(0,1500)")
time.sleep(1)
driver.execute_script("window.scrollTo(0,2000)")
time.sleep(1)
driver.execute_script("window.scrollTo(0,3000)")
time.sleep(1)
driver.execute_script("window.scrollTo(0,0)")
time.sleep(1)
driver.find_element(By.LINK_TEXT, "Imagenes").click()
time.sleep(1)
driver.execute_script("window.scrollTo(0,250)")
time.sleep(3)
# Inicializar ActionChains
actions = ActionChains(driver)

# Encontrar los cuadros por su clase
jugadores = driver.find_element(By.XPATH, "//div[@class='cuadro'][h2[text()='Jugadores Importantes']]")
estadios = driver.find_element(By.XPATH, "//div[@class='cuadro'][h2[text()='Estadios']]")
momentos = driver.find_element(By.XPATH, "//div[@class='cuadro'][h2[text()='Momentos Icónicos']]")

# Pasar el mouse sobre cada uno
actions.move_to_element(jugadores).perform()
time.sleep(2)

actions.move_to_element(estadios).perform()
time.sleep(2)

actions.move_to_element(momentos).perform()
time.sleep(2)

actions.move_to_element(jugadores).perform()
time.sleep(1)
driver.find_element(By.XPATH, "//div[@class='cuadro'][h2[text()='Jugadores Importantes']]").click()
time.sleep(2)
driver.execute_script("window.scrollTo(0,350)")

jugadores = driver.find_elements(By.CLASS_NAME, "jugador")

# Pasar el mouse sobre cada jugador
for jugador in jugadores:
    actions.move_to_element(jugador).perform()
    time.sleep(1)  # pausa para ver el efecto hove

time.sleep(2)

driver.execute_script("window.scrollTo(0,0)")
time.sleep(2)
driver.find_element(By.LINK_TEXT, "Comentarios").click()
time.sleep(2)
driver.execute_script("window.scrollTo(0,100)")
time.sleep(3)
#driver.find_element(By.ID,"Mete tu nombre").send_keys("correo@gmail.com")
#(//input[@placeholder='Mete tu nombre'])[1]
driver.find_element(By.XPATH,"//input[@placeholder='Mete tu nombre']").send_keys("Carlos Salazar ")
time.sleep(1)
driver.find_element(By.XPATH,"//textarea[@placeholder='Mete tu nombre']").send_keys("Este es el primer comentario")
time.sleep(3)
driver.find_element(By.XPATH, "//input[@value='Guardar']").click()
time.sleep(3)
driver.find_element(By.XPATH,"//input[@placeholder='Mete tu nombre']").send_keys("Juan Perez ")
time.sleep(1)
driver.find_element(By.XPATH,"//textarea[@placeholder='Mete tu nombre']").send_keys("Este es el segundo comentario")
time.sleep(3)
driver.find_element(By.XPATH, "//input[@value='Guardar']").click()
time.sleep(2)
driver.find_element(By.XPATH,"//input[@placeholder='Mete tu nombre']").send_keys("Cristiano Ronaldo")
time.sleep(1)
driver.find_element(By.XPATH,"//textarea[@placeholder='Mete tu nombre']").send_keys("Siiiu")
time.sleep(3)
driver.find_element(By.XPATH, "//input[@value='Guardar']").click()
driver.find_element(By.XPATH,"//input[@placeholder='Mete tu nombre']").send_keys("Lionel Messi")
time.sleep(1)
driver.find_element(By.XPATH,"//textarea[@placeholder='Mete tu nombre']").send_keys("Vos cuantas copas tenés")
time.sleep(3)
driver.find_element(By.XPATH, "//input[@value='Guardar']").click()
time.sleep(1)
driver.execute_script("window.scrollTo(0,500)")
#driver.find_element(By.XPATH, "driver.find_element(By.XPATH, "//input[@value='Guardar']").click()").click()
time.sleep(10)

driver.close()