import allure
from selenium.webdriver.common.by import By
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage

@allure.feature("Cart")
class TestCart:

    @allure.story("Remove item from cart")
    def test_remove_item(self, driver):
        # Login
        login = LoginPage(driver)
        login.open()
        login.enter_username("standard_user")
        login.enter_password("secret_sauce")
        login.click_login()

        # Add item
        inventory = InventoryPage(driver)
        inventory.add_item_to_cart("sauce-labs-backpack")

        # Go to cart
        inventory.open_cart()

        cart = CartPage(driver)

        # Verify item exists
        assert cart.get_product_name() == "Sauce Labs Backpack", "Item not found in cart"

        # Remove item
        cart.remove_item("sauce-labs-backpack")

        # Badge should disappear
        badge = driver.find_elements(By.CSS_SELECTOR, ".shopping_cart_badge")
        assert len(badge) == 0, "Cart badge should disappear after removal"

        # Item should be absent now
        assert cart.is_item_present("sauce-labs-backpack") is False, "Item still present after removal"
