import pytest
from selenium import webdriver
from pages.main_page import MainPage
from pages.login_page import LoginPage
from pages.forgot_password_page import ForgotPasswordPage
from pages.account_page import AccountPage
from api_methods import *
from pages.feed_page import FeedPage
from locators.account_page_locators import BTN_LOGOUT


def pytest_addoption(parser):
    parser.addoption("--browser", action="store", default="chrome", help="Browser name: chrome or firefox")


@pytest.fixture(scope="session")
def browser(request):
    browser_name = request.config.getoption("--browser")
    if browser_name == "chrome":
        driver = webdriver.Chrome()
    elif browser_name == "firefox":
        driver = webdriver.Firefox()
    else:
        raise ValueError(f"Unsupported browser: {browser_name}")

    yield driver
    driver.quit()


@pytest.fixture(scope='function')
def main_page(browser):
    """
    Открывает страницу Главная
    """
    (page := MainPage(browser)).open_page(MainPage.url)
    return page


@pytest.fixture(scope='function')
def login_page(browser):
    """
    Открывает страницу логина
    """
    (page := LoginPage(browser)).open_page(LoginPage.url)
    return page


@pytest.fixture(scope='class')
def new_user():
    email, password, name = generate_random_credentials()
    email, password, access_token = create_user(email, password, name)

    yield email, password, name, access_token

    delete_user(email, password, access_token)


@pytest.fixture(scope='class')
def new_user_with_order(new_user):
    email, password, name, access_token = new_user
    order_number, order_id = create_order(access_token)

    return email, password, name, order_number, order_id


@pytest.fixture(scope='function')
def authorized_user(browser, login_page, new_user):
    """
    Открывает страницу Главная авторизованным пользователем
    """
    email, password, name, _ = new_user
    login_page.login(email, password)
    return email, password, name


@pytest.fixture(scope='function')
def forgot_password_page(browser):
    """
    Открывает страницу Восстановления пароля
    """
    (page := ForgotPasswordPage(browser)).open_page(ForgotPasswordPage.url)
    return page


@pytest.fixture(scope='function')
def account_page(browser):
    """
    Открывает страницу аккаунта
    """
    (page := AccountPage(browser)).open_page(AccountPage.url)
    return page


@pytest.fixture(scope='function')
def feed_page(browser):
    """
    Открывает страницу Лента заказов
    """
    (page := FeedPage(browser)).open_page(FeedPage.url)
    return page


@pytest.fixture(scope='function')
def teardown_method(account_page):

    yield
    account_page.open_page(account_page.url)
    account_page.is_visible(BTN_LOGOUT)
    account_page.logout()
