import pytest
from selenium import webdriver


@pytest.fixture(scope="function")
def driver():
    options = webdriver.ChromeOptions()
    # Important: Run headless if you want to run inside a container without a display,
    # though Remote driver handles this on the node side.

    # Connect to the Selenium Standalone Chrome container defined in docker-compose
    # 'selenium-hub' is the service name in docker-compose
    driver = webdriver.Remote(
        command_executor='http://selenium-chrome:4444/wd/hub',
        options=options
    )

    driver.implicitly_wait(10)
    yield driver
    driver.quit()