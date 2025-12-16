import allure
from pages.base_page import BasePage
from locators.base_page_locators import BTN_CONSTRUCTOR
from locators.login_page_locators import *
from pages.forgot_password_page import ForgotPasswordPage
from locators.main_page_locators import BTN_CREATE_ORDER, SECTION_BURGER_INGREDIENTS
from urls import BASE_URL, LOGIN_URL


class LoginPage(BasePage):

    url = BASE_URL + LOGIN_URL

    @allure.step('Переходим на станицу восстановления пароля')
    def go_to_forgot_password(self):
        self.find_element(BTN_FORGOT_PASSWORD)
        self.click(BTN_FORGOT_PASSWORD)
        self.url_to_be(ForgotPasswordPage.url)

    @allure.step('Переходим на станицу конструктора')
    def go_to_constructor(self):
        self.click(BTN_CONSTRUCTOR)
        self.is_visible(SECTION_BURGER_INGREDIENTS)

    @allure.step('Авторизация пользователем')
    def login(self, email: str, password: str):
        self.find_element(INPUT_EMAIL).send_keys(email)
        self.find_element(INPUT_PASSWORD).send_keys(password)
        self.click(BTN_LOGIN)
        self.is_visible(BTN_CREATE_ORDER)

    @allure.step('Проверяем страницу логина')
    def check_login_page(self):
        assert self.find_element(INPUT_EMAIL), 'Не найдено поле ввода email'
        assert self.find_element(INPUT_PASSWORD), 'Не найден поле ввода пароля'
        assert self.find_element(BTN_LOGIN), 'Не найдена кнопка Войти'
