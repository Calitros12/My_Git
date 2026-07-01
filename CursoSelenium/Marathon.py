from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import winsound  # disponible en Windows

# Inicializa el navegador
driver = webdriver.Chrome()
driver.get("https://eventosdeportivos.com.mx/qromaraton2026maratonf")
driver.maximize_window()

# Refresca la página 100 veces cada 3 segundos
for i in range(10000):
    driver.refresh()
    print(f"Refresco número {i+1}")
    time.sleep(3)

    # Busca todos los botones que contengan el texto "ir"
    botones_ir = driver.find_elements(By.XPATH, "//input[@value='Ir']")

    if len(botones_ir) > 1:
        driver.execute_script("alert('¡Atención! Hay más de 2 botones de Ir en la página.')")
        # Reproduce un sonido de alarma (frecuencia 1000 Hz, duración 1000 ms)
        for _ in range(8):
            winsound.Beep(1000, 500)  # frecuencia 1000 Hz, duración 500 ms
            time.sleep(0.2)  # pequeña pausa entre beeps
        time.sleep(5)  # espera para que veas el pop-up
        break # opcional: detener el bucle cuando aparezca el pop-up

driver.quit()
