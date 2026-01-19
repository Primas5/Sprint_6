import allure
import pytest

from pages.main_page import MainPage
from pages.order_page import OrderPage

from helpers import *
from urls import Urls

@allure.title('Тесты на проверку заказа')
@allure.description('')
class TestOrderPage:

    @pytest.mark.parametrize('num', [0, 1])
    def test_first_order_button(self, num, driver):
        # перешли на страницу тестового приложения
        driver.get(Urls.START_URL)
        # создай объект класса главной страницы приложения
        home_page = MainPage(driver)
        # дождись загрузки главной страницы
        home_page.wait_for_element_visible(home_page.scooter_image)
        
        # дожидаемся клика
        home_page.wait_for_element_clickable(home_page.order_buttons[num])
        # кликаем
        home_page.click_element(home_page.order_buttons[num])

        order_page = OrderPage(driver)

        # дожидаемся ответа
        order_page.wait_for_element_visible(order_page.enter_first_name_field)
        first_name = select_random_first_name()
        order_page.send_text(order_page.enter_first_name_field, first_name)

        last_name = select_random_last_name()
        order_page.send_text(order_page.enter_last_name_field, last_name)

        adress = select_random_adress()
        order_page.send_text(order_page.enter_adress_field, adress)

        order_page.click_of_dropdown_element(order_page.select_subway_field, order_page.subway_field_text)

        number = select_random_number()
        order_page.send_text(order_page.enter_phone_number_field, number)

        order_page.click_element(order_page.next_button)

        order_page.click_of_dropdown_element(order_page.date_picker_destination_date_field, order_page.day_destination_date)

        order_page.click_of_dropdown_element(order_page.dropdown_rent_days_field, order_page.rent_days)
        
        order_page.click_element(order_page.colour)

        comment = select_random_comment_name()
        order_page.send_text(order_page.enter_comment_field, comment)

        order_page.click_element(order_page.order_button)

        order_page.wait_for_element_visible(order_page.yes_button)
        order_page.click_element(order_page.yes_button)

        final_text = order_page.get_text(order_page.order_number_text)
        # проверяем ответ
        assert 'Заказ оформлен' in final_text

        order_page.click_element(order_page.view_status_button)
        home_page.click_element(home_page.scooter_image)

        link = driver.current_url
        assert 'https://qa-scooter.praktikum-services.ru/' == link