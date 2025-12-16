import allure
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver import ActionChains
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.remote.webelement import WebElement


class BasePage:

    def __init__(self, driver):
        self.driver = driver

    @allure.step('Открываем страницу')
    def open_page(self, url: str):
        self.driver.get(url)

    @allure.step('Ищем элемент на странице')
    def find_element(self, locator: dict) -> WebElement:
        try:
            element = self.driver.find_element(by=locator['locator'][0], value=locator["locator"][1])
            self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
            return element
        except NoSuchElementException:
            raise NoSuchElementException(f"Элемент \"{locator['name']}\" не найден на странице")

    @allure.step('Ждём изменения текста в элементе')
    def wait_element_text_to_change(self, locator: dict, text: str, timeout: int = 3):
        WebDriverWait(self.driver, timeout).until_not(ec.text_to_be_present_in_element(
            text_=text,
            locator=locator["locator"]
        ))

    @allure.step('Ждём появление текста в элементе')
    def wait_element_text(self, locator: dict, text: str, timeout: int = 3):
        WebDriverWait(self.driver, timeout).until(ec.text_to_be_present_in_element(
            text_=text,
            locator=locator["locator"]
        ))

    @allure.step('Ищем элементы на странице')
    def find_elements(self, locator: dict):
        try:
            return self.driver.find_elements(by=locator['locator'][0], value=locator["locator"][1])
        except NoSuchElementException:
            raise NoSuchElementException(f"Элемент \"{locator['name']}\" не найден на странице")

    @allure.step('Проверяем, что элемент на странице виден')
    def is_visible(self, locator: dict, timeout: int = 5):
        return WebDriverWait(self.driver, timeout).until(ec.visibility_of_element_located(locator['locator']))

    @allure.step('Проверяем, что элемент кликабелен')
    def is_clickable(self, locator: dict, timeout: int = 5):
        return WebDriverWait(self.driver, timeout).until(ec.element_to_be_clickable(locator['locator']))

    @allure.step('Кликаем на элемент')
    def click(self, locator: dict):
        element = self.find_element(locator)
        if self.is_clickable(locator):
            element.click()
        else:
            raise NoSuchElementException('Элемент не кликабелен')

    @allure.step('Проверяем, что урл содержит строку')
    def url_contains(self, url: str, timeout: int = 3):
        WebDriverWait(self.driver, timeout).until(ec.url_contains(url))

    @allure.step('Проверяем, что урл соответствует строке')
    def url_to_be(self, url: str, timeout: int = 3):
        WebDriverWait(self.driver, timeout).until(ec.url_to_be(url))

    @allure.step('Перетаскиваем элемент на другой элемент')
    def drag_and_drop(self, source, target):
        action_chains = ActionChains(self.driver).drag_and_drop(source, target)
        action_chains.perform()

    @allure.step('Обновляем страницу')
    def refresh(self):
        current_url = self.driver.current_url
        self.driver.get(current_url)
