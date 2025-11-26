from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import allure

class InventoryPage(BasePage):

    @allure.step("Add item '{item_name}' to cart")
    def add_item_to_cart(self, item_name: str):
        locator = (By.ID, f"add-to-cart-{item_name}")
        self.click(locator)

    @allure.step("Get cart badge count")
    def get_badge_item_count(self):
        return self.get_text((By.CSS_SELECTOR, ".shopping_cart_badge"))

    @allure.step("Open cart page")
    def open_cart(self):
        self.click((By.CLASS_NAME, "shopping_cart_link"))
