import allure
import pytest

from locators.modal_page_locators import TITLE_ORDER_NUMBER
from locators.feed_page_locators import TOTAL_ORDERS, TOTAL_ORDERS_TODAY, ORDER_IN_PROGRESS
from api_methods import create_order


@pytest.mark.xfail(reason="Неправильно обновляется список заказов")
class TestOrderList:

    @allure.title('Проверка просмотра деталей заказа')
    def test_show_order_details(self, new_user_with_order, feed_page):
        _, _, _, order_number, order_id = new_user_with_order
        feed_page.show_order_details(order_number, order_id)
        assert feed_page.find_element(TITLE_ORDER_NUMBER).text == f'#0{order_number}'

    @pytest.mark.parametrize('locator', (TOTAL_ORDERS, TOTAL_ORDERS_TODAY))
    @allure.title('Проверка, что при создании нового заказа счётчик увеличивается')
    def test_count_new_order(self, feed_page, new_user, locator):
        orders_before = feed_page.get_orders(locator)
        _, _, _, access_token = new_user
        create_order(access_token)
        orders_after = feed_page.get_orders(locator)
        assert orders_after == str(int(orders_before) + 1)

    @allure.title('Проверка, что после оформления заказа его номер появляется в разделе В работе')
    def test_order_number_in_progress(self, new_user, feed_page):
        _, _, _, access_token = new_user
        order_number, _ = create_order(access_token)
        order_number_displayed = feed_page.get_orders(ORDER_IN_PROGRESS)
        assert order_number_displayed == f"0{order_number}"
