import allure
from pages.cart_page import CartPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

@allure.feature("Inventory")
@allure.description("Check adding item to cart")
class TestInventory:

    @allure.story("Add product to cart")
    def test_add_to_cart(self, driver):
        login = LoginPage(driver)
        login.open()
        login.enter_username("standard_user")
        login.enter_password("secret_sauce")
        login.click_login()

        assert "inventory" in driver.current_url

        inventory = InventoryPage(driver)
        inventory.add_item_to_cart("sauce-labs-backpack")

        count = inventory.get_badge_item_count()
        assert count == "1", "Badge counter must be 1"

        inventory.open_cart()

        cart = CartPage(driver)
        product_name = cart.get_product_name()

        assert product_name == "Sauce Labs Backpack"
