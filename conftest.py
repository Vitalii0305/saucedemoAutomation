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

    # Репорт
    test_result = request.node._store.get("_rep_call", None)

    # Якщо тест впав
    if test_result and test_result.excinfo is not None:
        # Screenshot
        allure.attach(
            driver.get_screenshot_as_png(),
            name="Screenshot",
            attachment_type=allure.attachment_type.PNG
        )

        # HTML DOM
        allure.attach(
            driver.page_source,
            name="DOM Snapshot",
            attachment_type=allure.attachment_type.HTML
        )

        # Browser console logs
        try:
            logs = driver.get_log("browser")
            allure.attach(
                str(logs),
                name="Browser Console Log",
                attachment_type=allure.attachment_type.TEXT
            )
        except:
            pass

    driver.quit()


def pytest_runtest_makereport(item, call):
    if call.when == "call":
        item._store["_rep_call"] = call
