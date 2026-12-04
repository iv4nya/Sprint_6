import allure

from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class OrderPage(BasePage):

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

    @allure.step("Ожидание загрузки поля имя на странице")
    def wait_element_name_field(self):
        self.wait_clickable_element(self.NAME_FIED)

    @allure.step("Клик на кнопку далее")
    def click_dalee(self):
        self.click_element(self.BUTTON_DALEE)

    @allure.step("Клик на метро")
    def click_metro(self, locator):
        self.click_element(locator)

    @allure.step("Ожидание загрузки поля аренды")
    def wait_rent_date_field(self):
        self.wait_clickable_element(self.RENT_DATE_FIELD)

    @allure.step("Клик на любое поле")
    def click_any_field(self, field):
        self.click_element(field)

    @allure.step("Клик на элемент календаря")
    def click_date(self, date):
        self.click_element(date)

    @allure.step("Клик на срок аренды в дропдауне")
    def click_rent_date(self, srok):
        self.click_element(srok)

    @allure.step("Клик на чекбокс")
    def click_checkbox(self, checkbox):
        self.click_element(checkbox)

    @allure.step("Клик на кнопку заказать")
    def click_order_button(self):
        self.click_element(self.BUTTON_ORDER_SCOOTER)

    @allure.step("Ожидание модалки подтверждения")
    def wait_confirm_modal_page(self):
        self.wait_clickable_element(self.CONFIRM_BUTTON)

    @allure.step("Клик на кнопку подтверждения")
    def click_confirm_button(self):
        self.click_element(self.CONFIRM_BUTTON)

    @allure.step("Ожидание модалки успеха")
    def wait_success_modal_page(self):
        self.wait_visible_element(self.CHECK_STATUS_BUTTON)
