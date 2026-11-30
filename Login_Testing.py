import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options

chrome_options = Options()
chrome_options.add_argument("--start-maximized")
driver = webdriver.Chrome(options = chrome_options)

try:
    driver.get("https://www.saucedemo.com/")
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    time.sleep(6)
    driver.find_element(By.ID, "login-button").click()
    time.sleep(6)
    current_url = driver.current_url
    page_title = driver.find_element(By.CLASS_NAME, "title").text
    assert "inventory.html" in current_url, f"login gagal, URL saat ini: {current_url}"
    assert page_title == "Products", f"Judul halaman tidak sesuai: {page_title}"
    print("Test Passed!!: Login berhasil dan halaman Products terverifikasi.")

except AssertionError as error:
    print(f"Test Failed: {error}")

finally:
    driver.quit()