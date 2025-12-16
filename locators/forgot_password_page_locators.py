from selenium.webdriver.common.by import By

TITLE_HEADER = {
    'locator': [By.XPATH, '//h2[text()="Восстановление пароля"]'],
    'name': 'Заголовок Восстановление пароля',
}
INPUT_EMAIL = {
    'locator': [By.XPATH, '//input[@name]'],
    'name': 'Поле ввода email'
}
BTN_RECOVER = {
    'locator': [By.XPATH, '//button[text()="Восстановить"]'],
    'name': 'Кнопка Восстановить'
}
