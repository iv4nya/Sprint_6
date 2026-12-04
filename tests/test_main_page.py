import allure
import pytest

from pages.main_page import MainPage
from data import dropdown_data


class TestDropDown:

    @allure.title("Проверка текста ответов в разделе вопросов")
    @pytest.mark.parametrize("dropdown, text_locator, expected_text", dropdown_data)
    def test_dropdown_expected_text(self, driver, dropdown, text_locator, expected_text):
        page = MainPage(driver)

        page.wait_element_dropdown_one()
        page.scroll_page_to_element(dropdown)
        page.click_dropdown(dropdown)

        assert page.dropdown_text(text_locator) == expected_text