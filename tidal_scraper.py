from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import time

options = Options()
options.binary_location = "/usr/bin/chromium"
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_argument("--disable-gpu")
options.add_argument("--window-size=1920,1080")

driver = webdriver.Chrome(options=options)

driver.get("https://listen.tidal.com")

input("Loguéate en TIDAL y presiona Enter aquí...")

playlist_url = input("Pega aquí la URL de la playlist de TIDAL: ")
driver.get(playlist_url)

time.sleep(5)

body = driver.find_element(By.CSS_SELECTOR, "body")
print(body.text)

input("Presiona Enter para cerrar...")
driver.quit()