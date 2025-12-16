import allure

from pages.account_page import AccountPage
from pages.login_page import LoginPage


class TestAccount:

    @allure.title("Проверка перехода в профиль пользователя")
    def test_go_to_profile(self, browser, teardown_method, authorized_user, main_page):
        email, password, name = authorized_user
        main_page.go_to_profile()
        AccountPage(browser).check_profile_data(email, password, name)

    @allure.title("Проверка перехода в Историю заказов пользователя с заказом")
    def test_go_to_order_history(self, browser, new_user_with_order, login_page, main_page, teardown_method):
        email, password, name, order_number, _ = new_user_with_order
        login_page.login(email, password)
        main_page.go_to_profile()
        AccountPage(browser).go_to_order_history()
        AccountPage(browser).check_orders(order_number)

    @allure.title("Проверка входа их аккаунта")
    def test_logout(self, browser, authorized_user, main_page):
        main_page.go_to_profile()
        AccountPage(browser).logout()
        LoginPage(browser).check_login_page()
