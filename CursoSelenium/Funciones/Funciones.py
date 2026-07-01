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

class Funciones_Globales():
    def __init__(self,driver):
        self.driver=driver

    def Tiempo(self,tie):
        t=time.sleep(tie)
        return t
    
    def Navegar(self, Url, Tiempo):
        self.driver.get(Url)
        self.driver.maximize_window()
        t= time.sleep(Tiempo)
        return t
    
    def Texto_Xpath(self,xpath,texto,Tiempo):
        val= self.driver.find_element(By.XPATH,xpath)
        val.clear()
        val.send_keys(texto)
        t= time.sleep(Tiempo)
        return t
    
    def Texto_Xpath_Valid(self,xpath, texto, Tiempo):
        try:
            val = WebDriverWait(self.driver,5).until(EC.visibility_of_element_located((By.XPATH,xpath)))
            val = self.driver.find_element(By.XPATH,xpath)
            val.clear()
            val.send_keys(texto)
            t= time.sleep(Tiempo)
            return t  
        except TimeoutException as ex:
            print(ex.msg)
            print("No se encontro el Elemento" + xpath)

    
    def Texto_ID(self,ID,texto,Tiempo):
        t= time.sleep(Tiempo)
        val= self.driver.find_element(By.ID,ID)
        val.clear()
        val.send_keys(texto)
        t= time.sleep(Tiempo)
        return t
    


