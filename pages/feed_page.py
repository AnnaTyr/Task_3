import allure

from pages.base_page import BasePage
from urls import BASE_URL, FEED_URL
from locators.feed_page_locators import *


class FeedPage(BasePage):

    url = BASE_URL + FEED_URL

    @allure.step("Показать детали заказов")
    def show_order_details(self, order_number: str, order_id: str):
        orders = self.find_elements(TITLE_ORDER_NUMBER)
        for order in orders:
            if order.text == f"#0{order_number}":
                order.click()
                break
        self.url_contains(order_id)

    @allure.step("Получить общее число заказов")
    def get_orders(self, locator):
        self.is_visible(locator)
        self.wait_element_text_to_change(
            text="Все текущие заказы готовы!",
            locator=locator
        )
        total_orders = self.find_element(locator).text
        return total_orders

    @allure.step("Проверить список заказов")
    def check_order_list(self, order_number: str):
        assert self.find_element(SECTION_ORDER_LIST), 'Не найден раздел списка заказов'
        assert self.find_element(SECTION_ORDER_DATA), 'не найден раздел данных о заказах'
        assert self.find_element(TITLE_ORDER_NUMBER).text == f"#0{order_number}", f'Не найден заказ {order_number}'

