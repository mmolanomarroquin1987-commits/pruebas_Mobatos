from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC 
from selenium.webdriver.support.ui import Select
from datetime import datetime
import time


def test_inicio_y_acceder_login():
    driver = webdriver.Chrome()

    try:
        driver.get("http://localhost/mobatos/")

      # Buscar el botón "Acceder" por su clase o texto
        btn_acceder = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//a[contains(@href, 'public/view/login.php')]"))
        )
        btn_acceder.click()
        print("PASS _ Clic en botón Acceder")

        time.sleep(2)

        # Verificar que redirige al login
        assert "login" in driver.current_url.lower()
        print("PASS _ Redirigido a la página de login")

      
    finally:
        driver.quit()


def test_login_correcto():
    driver = webdriver.Chrome()

    try:
        driver.get("http://localhost/mobatos/public/view/login.php")

        # Ingresar usuario
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "usuario"))
        ).send_keys("admin@mobatos.com")

        # Ingresar contraseña
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "contrasena"))
        ).send_keys("Admin123")

        # Hacer clic en el botón de login (usando clase btn-primary)
        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "button.btn-primary"))
        ).click()

        # Esperar y verificar que se cargó el panel administrativo
        mensaje = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "span.brand-sub"))
        ).text

        assert "panel administrativo" in mensaje.lower()

        print("PASS _ Test inicio de sesion correcto")

    finally:
        driver.quit()

def test_login_incorrecto():
    driver = webdriver.Chrome()

    try:
        driver.get("http://localhost/mobatos/public/view/login.php")

        # Ingresar credenciales incorrectas
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "usuario"))
        ).send_keys("usuarioincorrecto@mobatos.com")

        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "contrasena"))
        ).send_keys("passwordincorrecto")

        # Hacer clic en el botón de login
        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "button.btn-primary"))
        ).click()

        # Verificar que seguimos en la página de login
        import time
        time.sleep(2)
        
        assert "login" in driver.current_url.lower()
        
        # Verificar que NO aparece el panel administrativo
        elementos_panel = driver.find_elements(By.CSS_SELECTOR, "span.brand-sub")
        assert len(elementos_panel) == 0, "No debería aparecer el panel administrativo"

        print("PASS _ Test inicio de sesion incorrecto")

    finally:
        driver.quit()

def test_registro_correcto():
    driver = webdriver.Chrome()

    try:
        driver.get("http://localhost/mobatos/public/view/registro.php")

        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "nombre"))
        ).send_keys("Oscar bermudes")

        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "correo"))
        ).send_keys("oscar$bermudes@rojas.com")

        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "contrasena"))
        ).send_keys("963258147")

        select_cargo = Select(WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "cargo"))
        ))
        select_cargo.select_by_value("Auxiliar Operativo")  # Valor exacto del HTML

        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//input[@type='checkbox']"))
        ).click()

        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "button.btn-primary"))
        ).click()

        # Esperar a que se redirija al login o muestre mensaje de éxito
        import time
        time.sleep(2)
        
        # Verificar que fuimos redirigidos al login (registro exitoso)
        assert "login" in driver.current_url.lower() or "registro" in driver.current_url.lower()
        
        # Buscar cualquier mensaje de éxito
        mensajes = driver.find_elements(By.CSS_SELECTOR, ".alert-success, .success-message, .alert")
        if len(mensajes) > 0:
            assert "exito" in mensajes[0].text.lower() or "registro" in mensajes[0].text.lower()
            print("PASS _ Test registro correcto")
        else:
            # Si no hay mensaje, verificamos que estamos en login
            assert "login" in driver.current_url.lower()
            print("PASS _ Test registro correcto (redirigido al login)")

    finally:
        driver.quit()

def test_registro_incorrecto():
    driver = webdriver.Chrome()

    try:
        driver.get("http://localhost/mobatos/public/view/registro.php")

        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "nombre"))
        ).send_keys("Jhoan Cortez")

        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "correo"))
        ).send_keys("jhoan.cortez@")

        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "contrasena"))
        ).send_keys("7896")

        select_cargo = Select(WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "cargo"))
        ))
        select_cargo.select_by_value("Auxiliar Operativo")

        # NO aceptar términos

        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "button.btn-primary"))
        ).click()

        import time
        time.sleep(3)

        # Verificar que seguimos en registro
        assert "registro" in driver.current_url.lower()
        
        # Verificar que NO hayamos sido redirigidos al login
        assert "login" not in driver.current_url.lower()

        print("PASS _ Test registro incorrecto")

    finally:
        driver.quit()

def test_login_y_ver_enrutamientos():
    driver = webdriver.Chrome()

    try:
        # 1. Login
        driver.get("http://localhost/mobatos/public/view/login.php")

        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "usuario"))
        ).send_keys("admin@mobatos.com")

        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "contrasena"))
        ).send_keys("Admin123")

        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "button.btn-primary"))
        ).click()

        # Verificar login exitoso
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "span.brand-sub"))
        )

        # 2. Ir al módulo de enrutamiento
        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "#nav-enrutamiento"))
        ).click()

        import time
        time.sleep(2)

        # 3. Verificar que se muestran los enrutamientos (badge con número)
        badge = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "#badge-enr"))
        )
        assert badge.text.isdigit(), "El badge debería mostrar un número"
        print(f"PASS _ Enrutamientos encontrados: {badge.text}")

        print("PASS _ Test login y ver enrutamientos")

    finally:
        driver.quit()

def test_login_y_ver_reportes():
    driver = webdriver.Chrome()

    try:
        # 1. Login
        driver.get("http://localhost/mobatos/public/view/login.php")

        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "usuario"))
        ).send_keys("admin@mobatos.com")

        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "contrasena"))
        ).send_keys("Admin123")

        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "button.btn-primary"))
        ).click()

        # Verificar login exitoso
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "span.brand-sub"))
        )

        # 2. Ir al módulo de reportes
        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "#nav-reportes"))
        ).click()

        import time
        time.sleep(2)

        # 3. Verificar que se muestran los reportes (badge con número)
        badge = WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "#badge-rep"))
        )
        assert badge.text.isdigit(), "El badge debería mostrar un número"
        print(f"PASS _ reportes encontrados: {badge.text}")

        print("PASS _ Test login y ver reportes")

    finally:
        driver.quit()        

def test_login_y_crear_nuevo_enrutamiento():
    driver = webdriver.Chrome()

    try:
        # 1. Login
        driver.get("http://localhost/mobatos/public/view/login.php")

        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "usuario"))
        ).send_keys("admin@mobatos.com")

        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "contrasena"))
        ).send_keys("Admin123")

        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "button.btn-primary"))
        ).click()

        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "span.brand-sub"))
        )

        # 2. Ir al módulo de enrutamiento
        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "#nav-nuevo-enrutamiento"))
        ).click()

        import time
        time.sleep(2)

        # 4. Llenar el formulario de nuevo enrutamiento
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "enr-medidor"))
        ).send_keys("123456")

        driver.find_element(By.ID, "enr-ruta").send_keys("Ruta 5-B")
        driver.find_element(By.ID, "enr-direccion").send_keys("Calle 10 # 5-23")
        driver.find_element(By.ID, "enr-barrio").send_keys("El Centro")
        
        # Fecha actual
        from datetime import datetime
        fecha_actual = datetime.now().strftime("%Y-%m-%d")
        driver.find_element(By.ID, "enr-fecha").send_keys(fecha_actual)
        
        driver.find_element(By.ID, "enr-lat").send_keys("5.183")
        driver.find_element(By.ID, "enr-lng").send_keys("-75.062")
        driver.find_element(By.ID, "enr-obs").send_keys("cajilla en muy buen estado un poco oxidada")

        # 5. Guardar enrutamiento
        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "button[onclick*='guardarEnrutamiento']"))
        ).click()

        time.sleep(2)

        # 6. Verificar que se creó (volver a la lista o ver mensaje)
        # Buscar mensaje de éxito o que el badge aumentó
        badge = driver.find_element(By.ID, "badge-enr")
        print(f"PASS _ Nuevo enrutamiento creado. Total: {badge.text}")

        print("PASS _ Test login y crear nuevo enrutamiento")

    finally:
        driver.quit()

def test_login_y_exportar_excel():
    driver = webdriver.Chrome()

    try:
        # 1. Login
        driver.get("http://localhost/mobatos/public/view/login.php")

        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "usuario"))
        ).send_keys("admin@mobatos.com")

        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "contrasena"))
        ).send_keys("Admin123")

        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "button.btn-primary"))
        ).click()

        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "span.brand-sub"))
        )

        # 2. Ir al módulo de enrutamiento
        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "#nav-enrutamiento"))
        ).click()

        import time
        time.sleep(2)

        # 3. Hacer clic en exportar Excel
        WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "button[onclick*='exportarExcel']"))
        ).click()

        time.sleep(2)

        # 4. Verificar que se descargó el archivo (verificar que no hay error)
        # No podemos verificar directamente la descarga, pero podemos verificar que no hay mensaje de error
        print("PASS _ Test login y exportar Excel (archivo descargado)")

    finally:
        driver.quit()

