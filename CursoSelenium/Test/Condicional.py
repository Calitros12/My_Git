from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()
driver.get("https://demoqa.com/")
driver.maximize_window()

wait = WebDriverWait(driver, 10)
titulo = wait.until(EC.presence_of_element_located((By.XPATH, "//a[@href='https://demoqa.com']//img")))
# Desplaza la vista hasta el elemento
driver.execute_script("arguments[0].scrollIntoView(true);", titulo)
time.sleep(1)
print(titulo.is_displayed())
btn1 = driver.find_element(By.XPATH,"//a[@href='/elements']//div[@class='card mt-4 top-card']//div//div[@class='card-up']")

if (titulo.is_displayed()==True):
    print("Existe la imagen")
    btn1.click()
    time.sleep(2)
else:
    print("No existe la imagen")


time.sleep(2)
driver.close()
