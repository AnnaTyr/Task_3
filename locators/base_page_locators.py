from selenium.webdriver.common.by import By

BTN_ACCOUNT = {
    'locator': [By.XPATH, '//p[text()="Личный Кабинет"]'],
    'name': 'Кнопка Личный Кабинет'
}
BTN_CONSTRUCTOR = {
    'locator': [By.XPATH, '//p[text()="Конструктор"]'],
    'name': 'Кнопка Конструктор'
}
BTN_ORDER_LIST = {
    'locator': [By.XPATH, '//p[text()="Лента Заказов"]'],
    'name': 'Кнопка Лента Заказов'
}