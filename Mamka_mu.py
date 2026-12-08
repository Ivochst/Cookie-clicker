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

driver = uc.Chrome(
    options=options,
    user_data_dir=profile_path,
    use_subprocess=True
)
def product_clicker(product_class):
    if product_class == "product unlocked disabled":
        return False
    else:
        return True


try:
    driver.get("https://orteil.dashnet.org/cookieclicker/")
    wait = WebDriverWait(driver, 15)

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

   
    try:
        cookie_banner = driver.find_element(By.CLASS_NAME, "cc_btn_accept_all")
        cookie_banner.click()
    except:
        pass

    
    big_cookie = wait.until(EC.element_to_be_clickable((By.ID, "bigCookie")))
    for _ in range(50):
        big_cookie.click()
        time.sleep(0.05)

    time.sleep(5)
finally:
    driver.quit()