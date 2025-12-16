from selenium.webdriver.common.by import By

BTN_FORGOT_PASSWORD = {
    'locator': [By.XPATH, '//a[text()="Восстановить пароль"]'],
    'name': 'Кнопка Восстановить пароль',
}
INPUT_EMAIL = {
    'locator': [By.XPATH, '//input[@type="text"]'],
    'name': 'Поле ввода email',
}
INPUT_PASSWORD = {
    'locator': [By.XPATH, '//input[@type="password"]'],
    'name': 'Поле ввода пароля',
}
BTN_LOGIN = {
    'locator': [By.XPATH, '//button[text()="Войти"]'],
    'name': 'Кнопка Войти',
}
TITLE_HEADER = {
    'locator': [By.XPATH, '//h2[text()="Вход"]'],
    'name': 'Заголовок Войти',
}
