import allure

from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.action_chains import ActionChains

from locators import StarterPageLocators
from helpers import *

# класс главной страницы
class MainPage:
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

    @allure.step('Инициализируем драйвер')
    def __init__(self, driver):
        self.driver = driver

    @allure.step('Ждём когда элемент станет кликабельным')
    def wait_for_element_clickable(self, element):
        WebDriverWait(self.driver, 3).until(expected_conditions.element_to_be_clickable(element))

    @allure.step('Ждём когда элемент станет видимым')
    def wait_for_element_visible(self, element):
        WebDriverWait(self.driver, 3).until(expected_conditions.visibility_of_element_located(element))

    @allure.step('Ждём когда элемент пропадёт')
    def wait_for_element_invisible(self, element):
        WebDriverWait(self.driver, 10).until(expected_conditions.invisibility_of_element_located(element))

    @allure.step('Ждём количество открытых окон')
    def wait_for_number_of_windows_to_be(self, element):
        WebDriverWait(self.driver, 10).until(expected_conditions.number_of_windows_to_be(element))

    @allure.step('Ждём конкретно окно')
    def wait_for_title_is(self, element):
        WebDriverWait(self.driver, 30).until(expected_conditions.title_is(element))

    @allure.step('Наводимся и кликаем на элемент')
    def click_element(self, element):
        current_element = self.driver.find_element(*element)
        current_element.location_once_scrolled_into_view
        actions = ActionChains(self.driver)
        actions.move_to_element(current_element).click().perform()
    
    @allure.step('Получаем текст элемента')
    def get_text(self, element):
        return self.driver.find_element(*element).text