from pages.login_page import LoginPage


def test_valid_login(driver):
    page = LoginPage(driver).open()
    page.login("standard_user", "secret_sauce")
    assert "inventory" in driver.current_url


def test_invalid_password(driver):
    page = LoginPage(driver).open()
    page.login("standard_user", "wrong_password")
    assert "do not match" in page.get_error()


def test_locked_out_user(driver):
    page = LoginPage(driver).open()
    page.login("locked_out_user", "secret_sauce")
    assert "locked out" in page.get_error()