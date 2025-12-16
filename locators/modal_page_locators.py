from selenium.webdriver.common.by import By

TITLE_INGREDIENT_INFO = {
    'locator': [By.XPATH, '//h2[text()="Детали ингредиента"]'],
    'name': 'Заголовок Детали ингредиента',
}
INGREDIENT_NAME = {
    'locator': [By.XPATH, '//p[contains(@class, "text text_type_main-medium mb-8")]'],
    'name': 'Название ингредиента',
}
BTN_CLOSE = {
    'locator': [By.XPATH, '//div[contains(@class, "Modal_modal__container")]//button[contains(@class, "Modal_modal__close")]'],
    'name': 'Кнопка Закрыть',
}
MODAL_CONTAINER = {
    'locator': [By.XPATH, '//div[contains(@class, "Modal_modal__container")]'],
    'name': 'Контейнер модального окна'
}
TITLE_ORDER_IDENTIFIER = {
    'locator': [By.XPATH, '//p[text()="идентификатор заказа"]'],
    'name': 'Идентификатор заказа'
}
TITLE_ORDER_NUMBER = {
    'locator': [By.XPATH, '//p[@class="text text_type_digits-default mb-10 mt-5"]'],
    'name': 'Номер заказа в модальном окне'
}
