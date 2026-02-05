from pages.methods import LoginPage

url = "https://www.pcrichard.com/"

def test_invalid_login(driver):
    login_page = LoginPage(driver)
    login_page.load(url)
    login_page.sign_in()
    login_page.login()

    invalid = login_page.get_error_message()
    assert invalid == ("Invalid login or password. Passwords must be a minimum of eight (8) characters in length, "
                       "and contain at least one (1) upper case letter, and (1) lower case letter, and one (1) number.")