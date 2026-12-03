import allure
import pytest

from pages.main_page import MainPage
from pages.order_page import OrderPage
from data import url_main_page, url_yandex

class TestRedirect:

    @allure.title("Проверка редиректа по клику на надпись 'Самокат' в хедере")
    def test_scooter_logo_redirect(self, driver):
        mainpage = MainPage(driver)
        orderpage = OrderPage(driver)

        mainpage.click_order_button(mainpage.ORDER_BUTTON_HEADER)
        orderpage.wait_element_name_field()
        mainpage.click_scooter_logo()

        assert mainpage.get_current_url() == url_main_page

    @allure.title("Проверка редиректа по клику на надпись 'Яндекс' в хедере")
    def test_yandex_logo_redirect(self, driver):
        mainpage = MainPage(driver)

        mainpage.click_yandex_logo()
        mainpage.wait_new_tab()
        mainpage.switch_to_new_tab()
        mainpage.wait_url(url_yandex)

        assert mainpage.get_current_url() == url_yandex