from selenium.webdriver.common.by import By

def test_login_page_load(driver, base_url):
    driver.get(f"{base_url}/login")
    heading = driver.find_element(By.TAG_NAME, "h2")
    assert heading.text == "Login Page"