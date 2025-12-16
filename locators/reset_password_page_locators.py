from selenium.webdriver.common.by import By

INPUT_PASSWORD = {
    'locator': [By.XPATH, '//input[@type="password"]'],
    'name': 'Поле ввода пароля',
}
INPUT_PASSWORD_ACTIVE = {
    'locator': [By.XPATH, '//div[contains(@class, "input_status_active")]//input[@type="text"]'],
    'name': 'Поле ввода пароля с отображаемым паролем',
}
INPUT_CODE = {
    'locator': [By.XPATH, '//input[@type="text"]'],
    'name': 'Поле ввода кода',
}
ICN_EYE = {
    'locator': [By.XPATH, '//div[@class="input__icon input__icon-action"]'],
    'name': 'Иконка глазика для просмотра пароля',
}
TXT_HEADER = {
    'locator': [By.XPATH, '//h2[text()="Восстановление пароля"]'],
    'name': 'Заголовок Восстановление пароля',
}
