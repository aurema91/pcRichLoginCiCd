from selenium.webdriver.common.by import By

class LoginPageLocators:
    SIGN_IN_BUTTON =(By.XPATH, '//*[@id="maincontent"]/header/nav/div[1]/div/div[4]/div[2]/button/a/span[3]')
    EMAIL_INPUT = (By.ID, "login-form-email")
    PASSWORD_INPUT = (By.ID, "login-form-password")
    LOGIN_BUTTON = (By.XPATH, '//*[@id="login"]/form/button')
    INVALID_TEXT = (By.XPATH, '//*[@id="login"]/form/div[1]/text()')