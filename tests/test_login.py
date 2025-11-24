import allure
from pages.login_page import LoginPage

@allure.feature("Login")
class TestLogin:

    @allure.story("Valid login")
    def test_valid_login(self, driver):
        page = LoginPage(driver)

        page.open()
        page.enter_username("standard_user")
        page.enter_password("secret_sauce")
        page.click_login()

        assert "inventory" in driver.current_url

    @allure.story("Invalid login")
    def test_invalid_login(self, driver):
        page = LoginPage(driver)

        page.open()
        page.enter_username("wrong_user")
        page.enter_password("wrong_pass")
        page.click_login()

        assert "Epic sadface" in page.get_error()
