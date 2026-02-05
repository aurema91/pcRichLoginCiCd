from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
from pages.locators import LoginPageLocators
import pages.data

class LoginPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def load(self, url):
        self.driver.get(url)

    def sign_in(self):
        self.wait.until(ec.element_to_be_clickable(*LoginPageLocators.SIGN_IN_BUTTON)).click()

    def login(self):
        self.wait.until(ec.visibility_of_element_located(LoginPageLocators.LOGIN_BUTTON))
        self.driver.find_element(*LoginPageLocators.EMAIL_INPUT).send_keys(pages.data.email_address)
        self.driver.find_element(*LoginPageLocators.PASSWORD_INPUT).send_keys(pages.data.password)
        self.driver.find_element(*LoginPageLocators.LOGIN_BUTTON).click()

    def get_error_message(self):
        return self.wait.until(ec.visibility_of_element_located(LoginPageLocators.INVALID_TEXT)).text

