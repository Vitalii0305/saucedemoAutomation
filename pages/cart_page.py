from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import allure

class CartPage(BasePage):

    ITEM_NAME = (By.CSS_SELECTOR, ".inventory_item_name")

    @allure.step("Get product name from cart")
    def get_product_name(self):
        return self.get_text(self.ITEM_NAME)

    @allure.step("Remove item '{item_name}' from cart")
    def remove_item(self, item_name: str):
        locator = (By.ID, f"remove-{item_name}")
        self.click(locator)

    @allure.step("Check if item '{item_name}' is still present in cart")
    def is_item_present(self, item_name: str) -> bool:
        # Convert URL ID name to visible UI text
        # example: sauce-labs-backpack → Sauce Labs Backpack
        readable = " ".join(item_name.split("-")).title()

        elements = self.driver.find_elements(
            By.XPATH, f"//div[@class='inventory_item_name' and text()='{readable}']"
        )
        return len(elements) > 0
