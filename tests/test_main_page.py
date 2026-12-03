import allure

from pages.main_page import MainPage
from data import (
    dropdowntext_one, 
    dropdowntext_two, 
    dropdowntext_three, 
    dropdowntext_four, 
    dropdowntext_five, 
    dropdowntext_six, 
    dropdowntext_seven, 
    dropdowntext_eight
)


class TestDropDown:

    @allure.title("Проверка текста первого дропдауна")
    def test_dropdown_one_expected_text(self, driver):
        page = MainPage(driver)
        page.wait_element_dropdown_one()
        page.scroll_page_to_dropdown()
        page.click_dropdown(page.DROPDOWN_ONE)

        assert page.dropdown_text(page.TEXT_ONE) == dropdowntext_one

    @allure.title("Проверка текста второго дропдауна")
    def test_dropdown_two_expected_text(self, driver):
        page = MainPage(driver)
        page.wait_element_dropdown_one()
        page.scroll_page_to_dropdown()
        page.click_dropdown(page.DROPDOWN_TWO)

        assert page.dropdown_text(page.TEXT_TWO) == dropdowntext_two 

    @allure.title("Проверка текста третьего дропдауна")
    def test_dropdown_three_expected_text(self, driver):
        page = MainPage(driver)
        page.wait_element_dropdown_one()
        page.scroll_page_to_dropdown()
        page.click_dropdown(page.DROPDOWN_THREE)

        assert page.dropdown_text(page.TEXT_THREE) == dropdowntext_three

    @allure.title("Проверка текста четвёртого дропдауна")
    def test_dropdown_four_expected_text(self, driver):
        page = MainPage(driver)
        page.wait_element_dropdown_one()
        page.scroll_page_to_dropdown()
        page.click_dropdown(page.DROPDOWN_FOUR)

        assert page.dropdown_text(page.TEXT_FOUR) == dropdowntext_four

    @allure.title("Проверка текста пятого дропдауна")
    def test_dropdown_five_expected_text(self, driver):
        page = MainPage(driver)
        page.wait_element_dropdown_one()
        page.scroll_page_to_dropdown()
        page.click_dropdown(page.DROPDOWN_FIVE)

        assert page.dropdown_text(page.TEXT_FIVE) == dropdowntext_five

    @allure.title("Проверка текста шестого дропдауна")
    def test_dropdown_six_expected_text(self, driver):
        page = MainPage(driver)
        page.wait_element_dropdown_one()
        page.scroll_page_to_dropdown()
        page.click_dropdown(page.DROPDOWN_SIX)

        assert page.dropdown_text(page.TEXT_SIX) == dropdowntext_six

    @allure.title("Проверка текста седьмого дропдауна")
    def test_dropdown_seven_expected_text(self, driver):
        page = MainPage(driver)
        page.wait_element_dropdown_one()
        page.scroll_page_to_dropdown()
        page.click_dropdown(page.DROPDOWN_SEVEN)

        assert page.dropdown_text(page.TEXT_SEVEN) == dropdowntext_seven

    @allure.title("Проверка текста восьмого дропдауна")
    def test_dropdown_eight_expected_text(self, driver):
        page = MainPage(driver)
        page.wait_element_dropdown_one()
        page.scroll_page_to_dropdown()
        page.click_dropdown(page.DROPDOWN_EIGHT)

        assert page.dropdown_text(page.TEXT_EIGHT) == dropdowntext_eight      