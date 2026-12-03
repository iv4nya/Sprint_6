import allure

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions


class OrderPage:

    NAME_FIED = [By.XPATH, '//input[@placeholder="* Имя"]']
    SURNAME_FIELD = [By.XPATH, '//input[@placeholder="* Фамилия"]']
    ADRESS_FIELD = [By.XPATH, '//input[@placeholder="* Адрес: куда привезти заказ"]']
    METRO_FIELD = [By.XPATH, '//input[@placeholder="* Станция метро"]']
    PHONE_FIELD = [By.CSS_SELECTOR, 'input[placeholder*="Телефон"]']
    DATE_FIELD = [By.CSS_SELECTOR, 'input[placeholder="* Когда привезти самокат"]']
    RENT_DATE_FIELD = [By.CSS_SELECTOR, ".Dropdown-control"]
    COMMENT_FIELD = [By.XPATH, '//input[@placeholder="Комментарий для курьера"]']

    BUTTON_DALEE = [By.XPATH, '//button[contains(., "Далее")]']
    BUTTON_ORDER_SCOOTER = [By.XPATH, '//*[@id="root"]/div/div[2]/div[3]/button[2]']
    CONFIRM_BUTTON = [By.XPATH, '//button[text()="Да"]']
    CHECK_STATUS_BUTTON = [By.XPATH, '//button[text()="Посмотреть статус"]']
    
    BULVAR_ROKOSSOVSKOGO = [By.XPATH, '//button[contains(., "Бульвар Рокоссовского")]']
    CHERKIZOVSKAYA = [By.XPATH, '//button[contains(., "Черкизовская")]']
    DATE_TEN = [By.XPATH, '//div[@aria-label="Choose четверг, 10-е декабря 2026 г."]']
    DATE_ELEVEN = [By.XPATH, '//div[@aria-label="Choose пятница, 11-е декабря 2026 г."]']
    SUTKI = [By.XPATH, '//div[text()="сутки"]']
    BLACK_ZHEMCHUG = [By.XPATH, '//*[@id="black"]']
    GREY_BEZISHODNOST = [By.XPATH, '//*[@id="grey"]']
    DVOE_SUTOK = [By.XPATH, '//div[text()="двое суток"]']

    def __init__(self, driver):
        self.driver = driver

    @allure.step("Ожидание загрузки поля имя на странице")
    def wait_element_name_field(self):
        WebDriverWait(self.driver, 3).until(expected_conditions.element_to_be_clickable(self.NAME_FIED))

    @allure.step("Ввод значения в поле")
    def enter_value(self, locator, value):
        self.driver.find_element(*locator).send_keys(value)

    @allure.step("Клик на кнопку далее")
    def click_dalee(self):
        self.driver.find_element(*self.BUTTON_DALEE).click()

    @allure.step("Клик на метро")
    def click_metro(self, locator):
        self.driver.find_element(*locator).click()

    @allure.step("Ожидание загрузки поля аренды")
    def wait_rent_date_field(self):
        WebDriverWait(self.driver, 3).until(expected_conditions.element_to_be_clickable(self.RENT_DATE_FIELD))

    @allure.step("Клик на любое поле")
    def click_any_field(self, field):
        self.driver.find_element(*field).click()

    @allure.step("Клик на элемент календаря")
    def click_date(self, date):
        self.driver.find_element(*date).click()

    @allure.step("Клик на срок аренды в дропдауне")
    def click_rent_date(self, srok):
        self.driver.find_element(*srok).click()

    @allure.step("Клик на чекбокс")
    def click_checkbox(self, checkbox):
        self.driver.find_element(*checkbox).click()

    @allure.step("Клик на кнопку заказать")
    def click_order_button(self):
        self.driver.find_element(*self.BUTTON_ORDER_SCOOTER).click()

    @allure.step("Ожидание модалки подтверждения")
    def wait_confirm_modal_page(self):
        WebDriverWait(self.driver, 3).until(expected_conditions.element_to_be_clickable(self.CONFIRM_BUTTON))

    @allure.step("Клик на кнопку подтверждения")
    def click_confirm_button(self):
        self.driver.find_element(*self.CONFIRM_BUTTON).click()

    @allure.step("Ожидание модалки успеха")
    def wait_success_modal_page(self):
        WebDriverWait(self.driver, 3).until(expected_conditions.element_to_be_clickable(self.CHECK_STATUS_BUTTON))

    @allure.step("Проверка отображения элемента")
    def check_displayed_element(self, element):
        return self.driver.find_element(*element).is_displayed()