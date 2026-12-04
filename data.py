from pages.order_page import OrderPage
from pages.main_page import MainPage

url_main_page = 'https://qa-scooter.education-services.ru/'
url_yandex = 'https://ya.ru/'

dropdowntext_one = "Сутки — 400 рублей. Оплата курьеру — наличными или картой."
dropdowntext_two = "Пока что у нас так: один заказ — один самокат. Если хотите покататься с друзьями, можете просто сделать несколько заказов — один за другим."
dropdowntext_three = "Допустим, вы оформляете заказ на 8 мая. Мы привозим самокат 8 мая в течение дня. Отсчёт времени аренды начинается с момента, когда вы оплатите заказ курьеру. Если мы привезли самокат 8 мая в 20:30, суточная аренда закончится 9 мая в 20:30."
dropdowntext_four = "Только начиная с завтрашнего дня. Но скоро станем расторопнее."
dropdowntext_five = "Пока что нет! Но если что-то срочное — всегда можно позвонить в поддержку по красивому номеру 1010."
dropdowntext_six = "Самокат приезжает к вам с полной зарядкой. Этого хватает на восемь суток — даже если будете кататься без передышек и во сне. Зарядка не понадобится."
dropdowntext_seven = "Да, пока самокат не привезли. Штрафа не будет, объяснительной записки тоже не попросим. Все же свои."
dropdowntext_eight = "Да, обязательно. Всем самокатов! И Москве, и Московской области."

dropdown_data = [
    (
        MainPage.DROPDOWN_ONE,
        MainPage.TEXT_ONE,
        dropdowntext_one
    ),
    (
        MainPage.DROPDOWN_TWO,
        MainPage.TEXT_TWO,
        dropdowntext_two
    ),
    (
        MainPage.DROPDOWN_THREE,
        MainPage.TEXT_THREE,
        dropdowntext_three
    ),
    (
        MainPage.DROPDOWN_FOUR,
        MainPage.TEXT_FOUR,
        dropdowntext_four
    ),
    (
        MainPage.DROPDOWN_FIVE,
        MainPage.TEXT_FIVE,
        dropdowntext_five
    ),
    (
        MainPage.DROPDOWN_SIX,
        MainPage.TEXT_SIX,
        dropdowntext_six
    ),
    (
        MainPage.DROPDOWN_SEVEN,
        MainPage.TEXT_SEVEN,
        dropdowntext_seven
    ),
    (
        MainPage.DROPDOWN_EIGHT,
        MainPage.TEXT_EIGHT,
        dropdowntext_eight
    )
]

order_button = [
        MainPage.ORDER_BUTTON_HEADER,
        MainPage.ORDER_BUTTON_BOTTOM
]
order_data = [
    (
        "Дамир",
        "Тестов",
        "Улица Тестеров 54",
        "Бульвар Рокоссовского",
        OrderPage.BULVAR_ROKOSSOVSKOGO,
        "89261061111",
        OrderPage.DATE_TEN,
        OrderPage.SUTKI,
        OrderPage.BLACK_ZHEMCHUG,
        "Отличный самокат"
    ),
    (
        "Амир",
        "Амиров",
        "Улица уличная 22А",
        "Черкизовская",
        OrderPage.CHERKIZOVSKAYA,
        "89221113322",
        OrderPage.DATE_ELEVEN,
        OrderPage.DVOE_SUTOK,
        OrderPage.GREY_BEZISHODNOST,
        "Тыгыдым"
    )
]