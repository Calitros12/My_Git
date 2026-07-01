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

from Funciones import Funciones_Globales

t=4


class base_test(unittest.TestCase):

    def setUp(self):
        self.driver = webdriver.Chrome()  # Usa 'Chrome' con mayúscula
        #driver = webdriver.Firefox()  # Usa 'Chrome' con mayúscula
        
    
    def test1(self):
        driver = self.driver
        f= Funciones_Globales(driver)
        f.Navegar("https://www.saucedemo.com/",.5) # le paso dos argumentos URL y el tiempo

        #f.Texto_Xpath("//input[@id='user-name']", "Carlos", 1)
        #f.Texto_Xpath("//input[@id='password']", "1234", 1)

        #f.Texto_ID("user-name", "Carlos 222", 1)
        #f.Texto_ID("password", "admin123", 3)
        f.Texto_Xpath_Valid("//input[@id='user-name']", "Carlos", t)
        f.Texto_Xpath_Valid("//input[@id='password']", "admin12345", t)

    

    def tearDown(self):
        driver=self.driver
        #time.sleep(4)
        driver.close()


if __name__ == '__main__':
    unittest.main()
