import allure

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions

class BasePage:

    def __init__(self, driver):
        self.driver = driver

    @allure.step("Поиск элемента")
    def find_element(self, locator):
        return self.driver.find_element(*locator)

    @allure.step("Клик на элемент")
    def click_element(self, locator):
        self.find_element(locator).click()

    @allure.step("Ввод значения в поле")
    def enter_value(self, locator, value):
        self.find_element(locator).send_keys(value)

    @allure.step("Получение текста элемента")
    def get_element_text(self, locator):
        return self.find_element(locator).text

    @allure.step("Проверка отображения элемента")
    def check_displayed_element(self, locator):
        return self.find_element(locator).is_displayed()

    @allure.step("Ожидание появления элемента в DOM")
    def wait_presence_element(self, locator):
        return WebDriverWait(self.driver, 3).until(expected_conditions.presence_of_element_located(locator))

    @allure.step("Ожидание кликабельности элемента")
    def wait_clickable_element(self, locator):
        return WebDriverWait(self.driver, 3).until(expected_conditions.element_to_be_clickable(locator))

    @allure.step("Ожидание видимости элемента")
    def wait_visible_element(self, locator):
        return WebDriverWait(self.driver, 3).until(expected_conditions.visibility_of_element_located(locator))

    @allure.step("Прокрутка страницы до элемента")
    def scroll_page_to_element(self, locator):
        element = self.wait_presence_element(locator)
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center', behavior: 'instant'});", element)

    @allure.step("Переход по URL")
    def open_url(self, url):
        self.driver.get(url)

    @allure.step("Получение текущего URL")
    def get_current_url(self):
        return self.driver.current_url

    @allure.step("Ожидание перехода на URL")
    def wait_url(self, url):
        WebDriverWait(self.driver, 3).until(expected_conditions.url_to_be(url))

    @allure.step("Ожидание открытия новой вкладки")
    def wait_new_tab(self):
        WebDriverWait(self.driver, 3).until(expected_conditions.number_of_windows_to_be(2))

    @allure.step("Переключение на другую вкладку")
    def switch_to_new_tab(self):
        self.driver.switch_to.window(self.driver.window_handles[-1])