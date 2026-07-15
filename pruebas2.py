from selenium import webdriver
from selenium.webdriver.common.by import By
import time

def inicio_sesion_correcto():
    driver = webdriver.Chrome()
    try:
        driver.get("http://localhost/rutar_web/")
        time.sleep(2)

        driver.find_element(By.LINK_TEXT, "Registrarse").click()
        print("Click en Registrarse")
        time.sleep(2)

        driver.find_element(By.ID,"nombre_completo").send_keys("juan perez")
        time.sleep(2)

        driver.find_element(By.ID,"correo").send_keys("juan.col6@gamil.com")
        time.sleep(2)

        driver.find_element(By.ID,"contrasena").send_keys("jolo123")
        time.sleep(2)

    
        mensaje = driver.find_element(By.CSS_SELECTOR,"span.topbar-title").text

        if "inicio - mobatos" in mensaje.lower():
            print("PASS - Test inicio de sesion correcto")

        else:
            print("FAIL - Test inicio de sesion")     
    finally:
        driver.quit()
inicio_sesion_correcto()
             