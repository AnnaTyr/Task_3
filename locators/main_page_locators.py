from selenium.webdriver.common.by import By

INGREDIENT = {
    'locator': [By.XPATH, '//a[@href="/ingredient/'],
    'name': 'Ингредиент'
}
BTN_CREATE_ORDER = {
    'locator': [By.XPATH, '//button[text()="Оформить заказ"]'],
    'name': 'Кнопка Оформить заказ'
}
BTN_LOG_IN_ACCOUNT = {
    'locator': [By.XPATH, '//button[text()="Войти в аккаунт"]'],
    'name': 'Войти в аккаунт'
}
TITLE_CONSTRUCTOR_HEADER = {
    'locator': [By.XPATH, '//h1[text()="Соберите бургер"]'],
    'name': 'Заголовок Соберите бургер'
}
SECTION_BURGER_INGREDIENTS = {
    'locator': [By.XPATH, '//section[contains(@class, "BurgerIngredient")]'],
    'name': 'Раздел ингредиентов'
}
SECTION_BURGER_CONSTRUCTOR_BASKET = {
    'locator': [By.XPATH, '//section[contains(@class, "BurgerConstructor_basket")]'],
    'name': 'Корзина'
}
INGREDIENT_COUNT = {
    'locator': [By.XPATH, '//p[contains(@class, "counter")]'],
    'name': 'Каунтер кол-ва ингредиентов в корзине'
}
