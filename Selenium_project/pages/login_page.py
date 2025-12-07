
from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LoginPage(BasePage):
    USER = (By.ID, "user-name")
    PASS = (By.ID, "password")
    BTN = (By.ID, "login-button")

    def open_login(self):
        self.driver.get("https://www.saucedemo.com/")

    def login(self, user, pwd):
        self.write(self.USER, user)
        self.write(self.PASS, pwd)
        self.click(self.BTN)
