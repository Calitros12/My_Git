from selenium import webdriver
from selenium.webdriver.common.by  import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select
from selenium.common.exceptions import TimeoutException
import time
import unittest


class PruebaLogin(unittest.TestCase):

    def setUp(self):
        self.driver = webdriver.Chrome()  # Usa 'Chrome' con mayúscula
        #driver = webdriver.Firefox()  # Usa 'Chrome' con mayúscula
    """
    def test_login1(self):
        driver=self.driver
        driver.get("https://www.saucedemo.com/")
        self.driver.maximize_window()
        nom= driver.find_element(By.XPATH,"//input[@id='user-name']")
        pas= driver.find_element(By.XPATH,"//input[@id='password']")
        btn = driver.find_element(By.XPATH, "//input[@id='login-button']")
        
        nom.send_keys("Carlos")
        pas.send_keys("admin123")
        btn.click()

        error= driver.find_element(By.XPATH, "//div[@class='error-message-container error']")
        error = error.text
        #print(error)

        if (error == "Epic sadface: Username and password do not match any user in this service"):
            print("Los datos no son correctos")
            print("Prueba uno Ok")
            print("_______________________________________________________________")
        time.sleep(2)

    def test_login2(self):
        driver=self.driver
        driver.get("https://www.saucedemo.com/")
        self.driver.maximize_window()
        nom= driver.find_element(By.XPATH,"//input[@id='user-name']")
        pas= driver.find_element(By.XPATH,"//input[@id='password']")
        btn = driver.find_element(By.XPATH, "//input[@id='login-button']")
        
        nom.send_keys("")
        pas.send_keys("admin123")
        btn.click()

        error= driver.find_element(By.XPATH, "//div[@class='error-message-container error']")
        error = error.text
        #print(error)

        if (error == "Epic sadface: Username is required"):
            print("El nombre está vacio")
            print("Prueba dos Ok")
            print("_______________________________________________________________")
        time.sleep(3)

    def test_login3(self):
        driver=self.driver
        driver.get("https://www.saucedemo.com/")
        self.driver.maximize_window()
        nom= driver.find_element(By.XPATH,"//input[@id='user-name']")
        pas= driver.find_element(By.XPATH,"//input[@id='password']")
        btn = driver.find_element(By.XPATH, "//input[@id='login-button']")
        
        nom.send_keys("Carlos")
        pas.send_keys("")
        btn.click()

        error= driver.find_element(By.XPATH, "//div[@class='error-message-container error']")
        error = error.text
        #print(error)

        if (error == "Epic sadface: Password is required"):
            print("Falta el Password")
            print("Prueba 3 Ok")
            print("_______________________________________________________________")
        time.sleep(3)


    def test_login4(self):
        driver=self.driver
        driver.get("https://www.saucedemo.com/")
        self.driver.maximize_window()
        nom= driver.find_element(By.XPATH,"//input[@id='user-name']")
        pas= driver.find_element(By.XPATH,"//input[@id='password']")
        btn = driver.find_element(By.XPATH, "//input[@id='login-button']")
        
        nom.send_keys("")
        pas.send_keys("")
        btn.click()

        error= driver.find_element(By.XPATH, "//div[@class='error-message-container error']")
        error = error.text
        #print(error)

        if (error == "Epic sadface: Username is required"):
            print("Falta el Username y Password")
            print("Prueba 4 Ok")
            print("_______________________________________________________________")
        time.sleep(3)
        """
    def test_login5(self):
        driver=self.driver
        driver.get("https://www.saucedemo.com/")
        self.driver.maximize_window()
        nom= driver.find_element(By.XPATH,"//input[@id='user-name']")
        pas= driver.find_element(By.XPATH,"//input[@id='password']")
        btn = driver.find_element(By.XPATH, "//input[@id='login-button']")
        
        nom.send_keys("standard_user")
        pas.send_keys("secret_sauce")
        time.sleep(1)
        btn.click()

        logo= driver.find_element(By.XPATH, "//div[@class='app_logo']")
        logo.is_enabled()
        print(logo)
       

        
        time.sleep(3)

    


    def tearDown(self):
        driver=self.driver
        time.sleep(2)
        driver.close()


if __name__ == '__main__':
    unittest.main()
