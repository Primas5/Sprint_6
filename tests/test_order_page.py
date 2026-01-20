import allure
import pytest

from pages.main_page import MainPage
from pages.order_page import OrderPage

from data import DATA
from helpers import *

@allure.title('Тесты на проверку заказа')
@allure.description('')
class TestOrderPage:

    @allure.title('Проверка оформления заказа')
    @pytest.mark.parametrize('num', [0, 1])
    def test_first_order_button(self, num, driver):
        # создай объект класса главной страницы приложения
        home_page = MainPage(driver)
        # перешли на страницу тестового приложения
        home_page.open_test_url()
        # дождись загрузки главной страницы
        home_page.wait_for_main_page_load()

        # кликаем на кнопку заказа
        home_page.click_order_button(num)

        order_page = OrderPage(driver)

        # заполняем первый шаг формы
        first_name = select_random_first_name()
        last_name = select_random_last_name()
        adress = select_random_adress()
        number = select_random_number()
        order_page.fill_first_step(first_name, last_name, adress, number)

        # заполняем второй шаг формы
        comment = select_random_comment_name()
        order_page.fill_second_step(comment)

        # подтверждаем заказ
        order_page.confirm_order()

        # проверяем подтверждение
        final_text = order_page.get_order_confirmation_text()
        assert DATA.DATA_EXPECTED_AFTER_ORDER_TEXT in final_text

        # просматриваем статус
        order_page.view_order_status()
        home_page.click_element(home_page.scooter_image)

        link = driver.current_url
        assert DATA.DATA_EXPECTED_AFTER_CLICK_SCOOTER_URL == link
