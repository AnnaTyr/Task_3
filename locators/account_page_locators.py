from selenium.webdriver.common.by import By

BTN_HISTORY = {
    'locator': [By.XPATH, '//a[text()="История заказов"]'],
    'name': 'Кнопка История заказов'
}
BTN_LOGOUT = {
    'locator': [By.XPATH, '//button[text()="Выход"]'],
    'name': 'Кнопка Выход'
}
INPUT_NAME = {
    'locator': [By.XPATH, '//input[@name="Name"]'],
    'name': 'Поле Имя'
}
INPUT_LOGIN = {
    'locator': [By.XPATH, '//input[contains(@name, "name") and contains(@type, "text")]'],
    'name': 'Поле логин'
}
INPUT_PASSWORD = {
    'locator': [By.XPATH, '//input[contains(@name, "name") and contains(@type, "password")]'],
    'name': 'Поле пароль'
}
ORDER_HISTORY_LIST = {
    'locator': [By.XPATH, '//div[contains(@class, "OrderHistory_orderHistory")]'],
    'name': 'История заказов'
}
TITLE_ORDER_NUMBER = {
    'locator': [By.XPATH, '//p[@class="text text_type_digits-default"]'],
    'name': 'Номер заказа'
}