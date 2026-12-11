from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import undetected_chromedriver as uc
import time
import os 

brave_path = r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe"
profile_path = os.path.join(os.path.expanduser("~"), "Desktop", "brave_bot_profile")
os.makedirs(profile_path, exist_ok=True)

options = uc.ChromeOptions()
options.binary_location = brave_path
options.add_argument("--start-fullscreen")

driver = uc.Chrome(
    options=options,
    user_data_dir=profile_path,
    use_subprocess=True
)

def close_notifications():
    close_buttons = driver.find_elements(By.CLASS_NAME, "close")
    for btn in close_buttons:
        try:
            if btn.is_displayed():
                btn.click()
        except Exception:
                pass


def product_clicker(product_class):
    if "enabled" not in product_class:
        return False
    else:
        return True


def product_manager(products):
    for product in reversed(products):
        current_class = product.get_attribute("class")
        if product_clicker(current_class) == True:
            product.click()
        

try:
    driver.get("https://orteil.dashnet.org/cookieclicker/")
    wait = WebDriverWait(driver, 10)

    try:
        consent_btn = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "fc-cta-consent")))
        consent_btn.click()
        time.sleep(1)
    except Exception:
        pass

    try:
        lang_btn = wait.until(EC.element_to_be_clickable((By.ID, "langSelect-EN")))
        lang_btn.click()
        time.sleep(2)
    except:
        pass
    close_button = driver.find_elements(By.CLASS_NAME, "close")
    big_cookie = wait.until(EC.element_to_be_clickable((By.ID, "bigCookie")))
    while True:
        for _ in range(50):
            big_cookie.click()
        products = driver.find_elements(By.CLASS_NAME, "product")
        product_manager(products)
        close_notifications()

finally:
    driver.quit()