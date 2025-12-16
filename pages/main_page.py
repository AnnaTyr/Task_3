import allure

from pages.base_page import BasePage
from locators.base_page_locators import BTN_ACCOUNT, BTN_ORDER_LIST
from locators.account_page_locators import BTN_LOGOUT
from urls import BASE_URL, ACCOUNT_URLS, FEED_URL
from locators.main_page_locators import *
from pages.feed_page import TITLE_ORDER_LIST
from locators.modal_page_locators import *


class MainPage(BasePage):

    url = BASE_URL

    @allure.step('Переходим на страницу логина')
    def go_to_profile(self):
        self.click(BTN_ACCOUNT)
        self.url_contains(ACCOUNT_URLS['profile'])
        self.is_visible(BTN_LOGOUT)

    @allure.step('Переходим на страницу ленты заказов')
    def go_to_order_list(self):
        self.click(BTN_ORDER_LIST)
        self.url_contains(FEED_URL)
        self.is_visible(TITLE_ORDER_LIST)

    @allure.step('Кликаем на ингредиент в списке')
    def choose_ingredient(self, ingredient_id: str):
        ingredient = self.driver.find_element(By.XPATH, f'{INGREDIENT["locator"][1]}{ingredient_id}"]')
        ingredient.click()
        self.is_visible(TITLE_INGREDIENT_INFO)
        self.url_contains(f'/ingredient/{ingredient_id}')

    @allure.step('Добавляем ингредиент в заказ')
    def add_ingredient(self, ingredient_id: str):
        ingredient = self.driver.find_element(By.XPATH, f'{INGREDIENT["locator"][1]}{ingredient_id}"]')
        basket = self.find_element(SECTION_BURGER_CONSTRUCTOR_BASKET)
        self.drag_and_drop(ingredient, basket)

    @allure.step('Оформляем заказ')
    def create_order(self, ingredients: list):
        for ingredient in ingredients:
            self.add_ingredient(ingredient)
        self.click(BTN_CREATE_ORDER)
        self.is_visible(MODAL_CONTAINER)

    @allure.step('Проверяем страницу конструктора')
    def check_constructor(self, authorized: bool):
        assert self.find_element(TITLE_CONSTRUCTOR_HEADER)
        if authorized:
            assert self.find_element(BTN_CREATE_ORDER)
        else:
            assert self.find_element(BTN_LOG_IN_ACCOUNT)

    @allure.step("Проверяем, добавлен ли ингредиент")
    def check_ingredient_added(self, ingredient_id: str, count: int):
        assert self.driver.find_element(
            By.XPATH, f'//a[@href="/ingredient/{ingredient_id}"]{INGREDIENT_COUNT["locator"][1]}').text == str(count), \
            'Каунтер не увеличился'
