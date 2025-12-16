from selenium.webdriver.common.by import By

TITLE_ORDER_LIST = {
    'locator': [By.XPATH, '//h1[text()="Лента заказов"]'],
    'name': 'Заголовок Лента заказов'
}
SECTION_ORDER_LIST = {
    'locator': [By.XPATH, '//ul[contains(@class, "OrderFeed_list")]'],
    'name': 'Раздел списка заказов'
}
SECTION_ORDER_DATA = {
    'locator': [By.XPATH, '//div[contains(@class, "OrderFeed_ordersData")]'],
    'name': 'Раздел данных о заказах'
}
TITLE_ORDER_NUMBER = {
    'locator': [By.XPATH, '//p[@class="text text_type_digits-default"]'],
    'name': 'Номер заказа'
}
TOTAL_ORDERS = {
    'locator': [By.XPATH, '//div[@class="undefined mb-15"]//p[@class="OrderFeed_number__2MbrQ text text_type_digits-large"]'],
    'name': 'Количество заказов за все время'
}
TOTAL_ORDERS_TODAY = {
    'locator': [By.XPATH, '//p[text()="Выполнено за сегодня:"]/../p[2]'],
    'name': 'Количество заказов за сегодня'
}
ORDER_IN_PROGRESS = {
    'locator': [By.XPATH, '//ul[contains(@class, "orderListReady")]/li'],
    'name': 'Количество заказов за сегодня'
}
