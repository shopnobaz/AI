def test_dynamic_loading(driver, base_url):
    driver.get(f"{base_url}/dynamic_loading/1")
    assert "The Internet" in driver.title