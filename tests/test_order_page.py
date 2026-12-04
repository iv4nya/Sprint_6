import allure
import pytest

from pages.main_page import MainPage
from pages.order_page import OrderPage
from data import order_data, order_button


class TestOrder:

    @allure.title("Проверка оформления заказа")
    @pytest.mark.parametrize("order_button", order_button)
    @pytest.mark.parametrize(
        "name, surname, address, metro, metro_locator, phone, date, srok, colour, comment",
        order_data,
    )
    def test_create_order(
        self,
        driver,
        order_button,
        name,
        surname,
        address,
        metro,
        metro_locator,
        phone,
        date,
        srok,
        colour,
        comment,
    ):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)

        main_page.click_order_button(order_button)
        order_page.wait_element_name_field()
        order_page.enter_value(order_page.NAME_FIED, name)
        order_page.enter_value(order_page.SURNAME_FIELD, surname)
        order_page.enter_value(order_page.ADRESS_FIELD, address)
        order_page.enter_value(order_page.METRO_FIELD, metro)
        order_page.click_metro(metro_locator)
        order_page.enter_value(order_page.PHONE_FIELD, phone)
        order_page.click_dalee()

        order_page.wait_rent_date_field()
        order_page.click_any_field(order_page.DATE_FIELD)
        order_page.click_date(date)
        order_page.click_any_field(order_page.RENT_DATE_FIELD)
        order_page.click_rent_date(srok)
        order_page.click_checkbox(colour)
        order_page.enter_value(order_page.COMMENT_FIELD, comment)
        order_page.click_order_button()
        order_page.wait_confirm_modal_page()
        order_page.click_confirm_button()
        order_page.wait_success_modal_page()

        assert order_page.check_displayed_element(order_page.CHECK_STATUS_BUTTON)
