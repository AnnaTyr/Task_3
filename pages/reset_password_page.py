import allure
from pages.base_page import BasePage
from locators.reset_password_page_locators import *
from urls import BASE_URL, RESET_URL


class ResetPasswordPage(BasePage):

    url = BASE_URL + RESET_URL

    @allure.step('Проверяем страницу сброса пароля')
    def check_reset_password_page(self):
        assert self.find_element(TXT_HEADER), 'Не найден заголовок страницы'
        assert self.find_element(INPUT_PASSWORD), 'Не найдено поле ввода пароля'
        assert self.find_element(INPUT_CODE), 'Не найдено поле ввода кода'

    @allure.step('Показываем введённый пароль и проверяем его')
    def show_password_and_check(self, password):
        self.click(ICN_EYE)
        self.is_visible(INPUT_PASSWORD_ACTIVE)
        assert self.find_element(INPUT_PASSWORD_ACTIVE).get_attribute("value") == password, 'Пароль не соответствует ожидаемому'
