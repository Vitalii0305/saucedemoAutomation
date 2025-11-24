from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import allure

class LoginPage(BasePage):

    URL = "https://www.saucedemo.com/"

    USERNAME_INPUT = (By.XPATH, "//input[@data-test='username']")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")

    @allure.step("Open login page")
    def open(self):
        self.open_url(self.URL)

    @allure.step("Enter username: {username}")
    def enter_username(self, username):
        self.fill(self.USERNAME_INPUT, username)

    @allure.step("Enter password: {password}")
    def enter_password(self, password):
        self.fill(self.PASSWORD_INPUT, password)

    @allure.step("Click login button")
    def click_login(self):
        self.click(self.LOGIN_BUTTON)

    @allure.step("Read error message")
    def get_error(self):
        return self.get_text(self.ERROR_MESSAGE)
