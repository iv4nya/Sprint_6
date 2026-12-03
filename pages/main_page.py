import allure

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions


class MainPage:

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

    def __init__(self, driver):
        self.driver = driver

    @allure.step("Проскроллить страницу до последнего дропдауна")
    def scroll_page_to_dropdown(self):
        element = self.driver.find_element(*self.DROPDOWN_EIGHT)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)

    @allure.step("Кликнуть на дропдаун")
    def click_dropdown(self, locator):
        self.driver.find_element(*locator).click()

    @allure.step("Получить текст дропдауна")
    def dropdown_text(self, locator):
        return self.driver.find_element(*locator).text

    @allure.step("Дождаться появления в DOM первого дропдауна")
    def wait_element_dropdown_one(self):
        WebDriverWait(self.driver, 3).until(expected_conditions.presence_of_element_located(self.DROPDOWN_ONE))

    @allure.step("Тапнуть на кнопку заказа")
    def click_order_button(self, locator):
        element = self.driver.find_element(*locator)
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        element.click()

    @allure.step("Проскроллить страницу до кнопки заказать внизу")
    def scroll_page_to_order_button(self):
        element = self.driver.find_element(*self.ORDER_BUTTON_BOTTOM)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)

    @allure.step("Кликнуть на надпись 'самокат' в хедере")
    def click_scooter_logo(self):
        self.driver.find_element(*self.SCOORER_HEADER_LOGO).click()

    @allure.step("Получить урл текущей страницы")
    def get_current_url(self):
        return self.driver.current_url

    @allure.step("Кликнуть на надпись 'Яндекс' в хедере")
    def click_yandex_logo(self):
        self.driver.find_element(*self.YANDEX_HEADER_LOGO).click()

    @allure.step("Ожидание открытия новой вкладки")
    def wait_new_tab(self):
        WebDriverWait(self.driver, 3).until(expected_conditions.number_of_windows_to_be(2))

    @allure.step("Переключение на новую вкладку")
    def switch_to_new_tab(self):
        self.driver.switch_to.window(self.driver.window_handles[-1])

    @allure.step("Ожидание перехода на урл")
    def wait_url(self, url):
        WebDriverWait(self.driver, 3).until(expected_conditions.url_to_be(url))