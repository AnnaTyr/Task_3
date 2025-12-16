import allure
from pages.base_page import BasePage
from locators.forgot_password_page_locators import *
from pages.reset_password_page import ResetPasswordPage
from urls import BASE_URL, FORGOT_PASSWORD_URL


class ForgotPasswordPage(BasePage):

    url = BASE_URL + FORGOT_PASSWORD_URL

    @allure.step('Проверяем наличие элементов на странице')
    def check_forgot_password_page(self):
        assert self.find_element(TITLE_HEADER), 'Не найден заголовок'
        assert self.find_element(INPUT_EMAIL), 'Не найдено поле ввода email'
        assert self.find_element(BTN_RECOVER), 'Не найдена кнопка восстановления пароля'

    @allure.step('Переходим на страницу сброса пароля')
    def go_to_reset_password(self, email):
        self.find_element(INPUT_EMAIL).send_keys(email)
        self.click(BTN_RECOVER)
        self.url_to_be(ResetPasswordPage.url)
