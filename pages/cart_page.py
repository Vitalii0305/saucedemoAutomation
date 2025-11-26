from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import allure

class CartPage(BasePage):

    ITEM_NAME = (By.CSS_SELECTOR, ".inventory_item_name")

    @allure.step("Get product name from cart")
    def get_product_name(self):
        return self.get_text(self.ITEM_NAME)
