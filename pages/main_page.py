import allure

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from pages.base_page import BasePage


class MainPage(BasePage):

    DROPDOWN_ONE = [By.ID, 'accordion__heading-0']
    DROPDOWN_TWO = [By.ID, 'accordion__heading-1']
    DROPDOWN_THREE = [By.ID, 'accordion__heading-2'] 
    DROPDOWN_FOUR = [By.ID, 'accordion__heading-3']
    DROPDOWN_FIVE = [By.ID, 'accordion__heading-4']
    DROPDOWN_SIX = [By.ID, 'accordion__heading-5']
    DROPDOWN_SEVEN =[By.ID, 'accordion__heading-6']
    DROPDOWN_EIGHT = [By.ID, 'accordion__heading-7']

    TEXT_ONE = [By.ID, 'accordion__panel-0']
    TEXT_TWO = [By.ID, 'accordion__panel-1']
    TEXT_THREE = [By.ID,'accordion__panel-2']
    TEXT_FOUR = [By.ID, 'accordion__panel-3']
    TEXT_FIVE = [By.ID, 'accordion__panel-4']
    TEXT_SIX = [By.ID, 'accordion__panel-5']
    TEXT_SEVEN = [By.ID, 'accordion__panel-6']
    TEXT_EIGHT = [By.ID, 'accordion__panel-7']

    ORDER_BUTTON_HEADER = [By.CSS_SELECTOR, '.Button_Button__ra12g:not(.Button_Middle__1CSJM)']
    ORDER_BUTTON_BOTTOM = [By.CSS_SELECTOR, '.Button_Button__ra12g.Button_Middle__1CSJM']
    SCOORER_HEADER_LOGO = [By.CSS_SELECTOR, '.Header_LogoScooter__3lsAR']
    YANDEX_HEADER_LOGO = [By.CSS_SELECTOR, '.Header_LogoYandex__3TSOI']

    @allure.step("Кликнуть на дропдаун")
    def click_dropdown(self, locator):
        self.click_element(locator)

    @allure.step("Получить текст дропдауна")
    def dropdown_text(self, locator):
        return self.get_element_text(locator)

    @allure.step("Дождаться появления в DOM первого дропдауна")
    def wait_element_dropdown_one(self):
        self.wait_presence_element(self.DROPDOWN_ONE)

    @allure.step("Тапнуть на кнопку заказа")
    def click_order_button(self, locator):
        self.scroll_page_to_element(locator)
        self.click_element(locator)

    @allure.step("Кликнуть на надпись 'самокат' в хедере")
    def click_scooter_logo(self):
        self.click_element(self.SCOORER_HEADER_LOGO)

    @allure.step("Кликнуть на лого яндекса")
    def click_yandex_logo(self):
        self.click_element(self.YANDEX_HEADER_LOGO) 