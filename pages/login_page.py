from pages.base_page import BasePage

class LoginPage(BasePage):
    def open(self, base_url):
        self.driver.get(f"{base_url}/login")