import allure
import random

import pytest

from pages.main_page import MainPage
from pages.feed_page import FeedPage
from api_methods import get_ingredient_ids_and_names
from locators.modal_page_locators import INGREDIENT_NAME, BTN_CLOSE, TITLE_INGREDIENT_INFO, TITLE_ORDER_IDENTIFIER


class TestMainFunctionality:

    @allure.title('Проверка перехода в конструктор')
    def test_go_to_constructor_unauthorized_user(self, browser, login_page):
        login_page.go_to_constructor()
        MainPage(browser).check_constructor(authorized=False)

    @allure.title('Проверка перехода в конструктор')
    def test_go_to_constructor_authorized_user(self, main_page, teardown_method, authorized_user):
        main_page.check_constructor(authorized=True)

    @allure.title('Проверка перехода в ленту заказов пользователем с заказом')
    def test_go_to_order_list_authorised_user_with_order(self, browser, new_user_with_order, login_page, teardown_method):
        email, password, name, order_number, _ = new_user_with_order
        login_page.login(email, password)
        MainPage(browser).go_to_order_list()
        FeedPage(browser).check_order_list(order_number)

    @allure.title('Проверка просмотра информации об ингредиенте')
    def test_show_ingredient_info(self, main_page):
        ids, names = get_ingredient_ids_and_names()
        ingredient_id = random.choice(ids)
        ingredient_name = names[ids.index(ingredient_id)]
        main_page.choose_ingredient(ingredient_id)
        assert main_page.find_element(INGREDIENT_NAME).text == ingredient_name

    @allure.title('Проверка закрытия модального окна с информацией об ингредиенте')
    @pytest.mark.xfail(reason='Модальное окно остается в списке локаторов на странице после закрытия модального окна')
    def test_close_ingredient_modal(self, main_page):
        ids, _ = get_ingredient_ids_and_names()
        ingredient_id = random.choice(ids)
        main_page.choose_ingredient(ingredient_id)
        main_page.click(BTN_CLOSE)
        assert not main_page.find_element(TITLE_INGREDIENT_INFO)

    @allure.title('Проверка увеличения каунтера при добавлении ингредиента в заказ')
    def test_ingredient_counter(self, main_page):
        ids, _ = get_ingredient_ids_and_names()
        ingredient_id = random.choice(ids)
        main_page.add_ingredient(ingredient_id)
        main_page.check_ingredient_added(ingredient_id, 1)

    @allure.title('Проверка создания заказа авторизованным пользователем')
    def test_create_order_authorized_user(self, browser, teardown_method, authorized_user, main_page):
        ids, _ = get_ingredient_ids_and_names()
        three_ingredients = random.sample(ids, 3)
        main_page.create_order(three_ingredients)
        assert main_page.find_element(TITLE_ORDER_IDENTIFIER)
