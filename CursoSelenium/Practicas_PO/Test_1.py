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

from Funciones.Funciones import Funciones_Globales


class base_test(unittest.TestCase):

    def setUp(self):
        self.driver = webdriver.Chrome()  # Usa 'Chrome' con mayúscula
        #driver = webdriver.Firefox()  # Usa 'Chrome' con mayúscula
        
    
    def test1(self):
        driver = self.driver
        f=Funciones_Globales(driver)
        f.saludos()

    def tearDown(self):
        driver=self.driver
        time.sleep(4)
        driver.close()


if __name__ == '__main__':
    unittest.main()
