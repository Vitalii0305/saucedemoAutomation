import pytest
import allure
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

@pytest.fixture
def driver(request):
    options = Options()
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(5)

    yield driver

    # Отримуємо результат тесту
    test_result = request.node._store.get("_rep_call", None)

    # Якщо тест впав — додаємо скріншот
    if test_result and test_result.failed:
        allure.attach(
            driver.get_screenshot_as_png(),
            name="failure_screenshot",
            attachment_type=allure.attachment_type.PNG
        )

    driver.quit()


# Новий правильний хук для Pytest 9.x
def pytest_runtest_makereport(item, call):
    if call.when == "call":
        item._store["_rep_call"] = call
