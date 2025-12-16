import allure
from faker import Faker
from locators.reset_password_page_locators import INPUT_PASSWORD
from pages.forgot_password_page import ForgotPasswordPage
from pages.reset_password_page import ResetPasswordPage


class TestForgotPassword:

    @allure.title("Проверка перехода на страницу восстановления пароля")
    def test_go_to_forgot_password(self, browser, login_page):
        login_page.go_to_forgot_password()
        ForgotPasswordPage(browser).check_forgot_password_page()

    @allure.title("Проверка перехода на страницу сброса пароля")
    def test_go_to_reset_password(self, browser, forgot_password_page):
        fake = Faker()
        email = fake.email()
        forgot_password_page.go_to_reset_password(email)
        ResetPasswordPage(browser).check_reset_password_page()

    @allure.title("Проверка просмотра пароля")
    def test_show_password(self, browser, forgot_password_page):
        fake = Faker()
        email = fake.email()
        password = fake.password()
        forgot_password_page.go_to_reset_password(email)
        ResetPasswordPage(browser).find_element(INPUT_PASSWORD).send_keys(password)
        ResetPasswordPage(browser).show_password_and_check(password)
