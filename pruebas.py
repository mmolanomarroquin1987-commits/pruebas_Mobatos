from selenium import webdriver
from selenium.webdriver.common.by import By
import time

def inicio_sesion_correcto():
    driver = webdriver.Chrome()
    try:
        driver.get("http://localhost/mobatos/public/view/login.php")
        time.sleep(2)
        driver.find_element(By.ID,"usuario").send_keys("admin@mobatos.com")
        time.sleep(2)
        driver.find_element(By.ID,"contrasena").send_keys("Admin123")
        time.sleep(2)
        driver.find_element(By.CSS_SELECTOR,"button").click()
        time.sleep(2)
        
        mensaje = driver.find_element(By.CSS_SELECTOR,"span.brand-sub").text
        if "panel administrativo" in mensaje.lower():
            print("PASS - Test inicio de sesion correcto")
        else:
            print("FAIL - Test inicio de sesion")     
    finally:
        driver.quit()
inicio_sesion_correcto()
             
