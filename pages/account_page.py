import allure

from pages.base_page import BasePage
from locators.account_page_locators import *
from locators.login_page_locators import TITLE_HEADER
from urls import *


class AccountPage(BasePage):

    url = BASE_URL + ACCOUNT_URLS['account']

    @allure.step('Проверяем, что отображается профиль пользователя')
    def check_profile_data(self, email, password, name):
        assert self.find_element(INPUT_NAME).get_attribute("value") == name, 'Имя пользователя не соответствует ожидаемому'
        assert self.find_element(INPUT_LOGIN).get_attribute("value") == email, 'email пользователя не соответствует ожидаемому'
        assert self.find_element(INPUT_PASSWORD).get_attribute("value") != password, 'Отображается пароль'

    @allure.step('Переходим к истории заказов')
    def go_to_order_history(self):
        self.click(BTN_HISTORY)
        self.url_contains(ORDER_HISTORY_URL)
        self.is_visible(ORDER_HISTORY_LIST)

    @allure.step('Проверяем заказы пользователя')
    def check_orders(self, order_number):
        assert self.find_element(TITLE_ORDER_NUMBER).text == f"#0{order_number}", f'У пользователя не найден заказ {order_number}'

    @allure.step('Выходим из аккаунта')
    def logout(self):
        self.click(BTN_LOGOUT)
        self.url_contains(LOGIN_URL)
        self.is_visible(TITLE_HEADER)
