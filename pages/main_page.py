import allure

from locators import StarterPageLocators
from pages.base_page import BasePage
from data import DATA
from urls import Urls

# класс главной страницы
class MainPage(BasePage):
    scooter_image = StarterPageLocators.SCOOTER_IMAGE
    yandex_image = StarterPageLocators.YANDEX_IMAGE

    questions = {
        0 : StarterPageLocators.FIRST_QUESTION,
        1 : StarterPageLocators.SECOND_QUESTION,
        2 : StarterPageLocators.THIRD_QUESTION,
        3 : StarterPageLocators.FOURTH_QUESTION,
        4 : StarterPageLocators.FIFTH_QUESTION,
        5 : StarterPageLocators.SIXTH_QUESTION,
        6 : StarterPageLocators.SEVENTH_QUESTION,
        7 : StarterPageLocators.EIGHTH_QUESTION
    }
    answers = {
        0 : StarterPageLocators.FIRST_ANSWER,
        1 : StarterPageLocators.SECOND_ANSWER,
        2 : StarterPageLocators.THIRD_ANSWER,
        3 : StarterPageLocators.FOURTH_ANSWER,
        4 : StarterPageLocators.FIFTH_ANSWER,
        5 : StarterPageLocators.SIXTH_ANSWER,
        6 : StarterPageLocators.SEVENTH_ANSWER,
        7 : StarterPageLocators.EIGHTH_ANSWER
    }

    order_buttons = {
        0 : StarterPageLocators.FIRST_ORDER_BUTTON,
        1 : StarterPageLocators.SECOND_ORDER_BUTTON
    }

    status_button = StarterPageLocators.STATUS_BUTTON

    @allure.step('Ждём загрузки главной страницы')
    def wait_for_main_page_load(self):
        self.wait_for_element_visible(self.scooter_image)

    @allure.step('Получаем текст ответа на вопрос')
    def get_answer_text(self, num):
        self.wait_for_element_clickable(self.questions[num])
        self.click_element(self.questions[num])
        self.wait_for_element_visible(self.answers[num])
        return self.get_text(self.answers[num])

    @allure.step('Кликаем на изображение Яндекса')
    def click_yandex_image(self):
        self.click_element(self.yandex_image)

    @allure.step('Кликаем на кнопку заказа')
    def click_order_button(self, num):
        self.wait_for_element_clickable(self.order_buttons[num])
        self.click_element(self.order_buttons[num])

    @allure.step('Переходим по ссылке на главную страницу')
    def open_test_url(self):
        self.open_url(Urls.START_URL)