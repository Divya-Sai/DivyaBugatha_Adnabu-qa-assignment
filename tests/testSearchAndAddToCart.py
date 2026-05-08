from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

def test_search_and_add_to_cart():

    # Launch browser
    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install())
    )

    driver.maximize_window()
    wait = WebDriverWait(driver, 15)

    driver.get("https://adnabu-store-assignment1.myshopify.com/")

    # Enter store password
    password_box = wait.until(
        EC.visibility_of_element_located((By.ID, "password"))
    )
    password_box.send_keys("AdNabuQA")

    enter_button = driver.find_element(By.XPATH, "//button[@type='submit']")
    enter_button.click()

    # Click search icon
    search_icon = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//summary[contains(@aria-label,'Search')]"))
    )
    search_icon.click()

    # Enter product name
    search_box = wait.until(
        EC.visibility_of_element_located((By.NAME, "q"))
    )
    search_box.send_keys("Selling Plans Ski Wax")

    # Select product
    product = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//a[contains(@href,'selling-plans-ski-wax')]"))
    )
    product.click()

    # Add to cart
    add_to_cart = wait.until(
        EC.element_to_be_clickable((By.ID, "ProductSubmitButton-template--19850788667482__main"))
    )
    add_to_cart.click()

    # Verify cart drawer opened
    cart_drawer = wait.until(
    EC.visibility_of_element_located(
        (By.CLASS_NAME, "drawer__inner")
    )
 )
    #Verify cart is displayed
    assert cart_drawer.is_displayed()
    print("Product added to cart successfully")
    driver.quit()





