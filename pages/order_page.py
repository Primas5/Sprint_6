import allure

from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.action_chains import ActionChains

from locators import OrderFirstPageLocators,OrderSecondPageLocators,ConfirmOrderMadalWindowLocators,CurentOrderMadalWindowLocators
from helpers import *

class OrderPage:
    # создай локатор для поля «Учебный тренажер» в профиле пользователя
    enter_first_name_field = OrderFirstPageLocators.ENTER_FIRST_NAME_FIELD
    enter_last_name_field = OrderFirstPageLocators.ENTER_LAST_NAME_FIELD
    enter_adress_field = OrderFirstPageLocators.ENTER_ADRESS_FIELD
    select_subway_field = OrderFirstPageLocators.SELECT_SUBWAY_FIELD
    subway_field_text = OrderFirstPageLocators.SUBWAY_FIELD_TEXT
    enter_phone_number_field = OrderFirstPageLocators.ENTER_PHONE_NUMBER_FIELD
    next_button = OrderFirstPageLocators.NEXT_BUTTON

    date_picker_destination_date_field = OrderSecondPageLocators.DATE_PICKER_DESTINATION_DATE_FIELD
    day_destination_date = OrderSecondPageLocators.DAY_DESTINATION_DATE
    dropdown_rent_days_field = OrderSecondPageLocators.DROPDOWN_RENT_DAYS_FIELD
    rent_days = OrderSecondPageLocators.RENT_DAYS
    checkbox_colour_field = OrderSecondPageLocators.CHECKBOX_COLOUR_FIELD
    colour = OrderSecondPageLocators.COLOUR
    enter_comment_field = OrderSecondPageLocators.ENTER_COMMENT_FIELD
    back_button = OrderSecondPageLocators.BACK_BUTTON
    order_button = OrderSecondPageLocators.ORDER_BUTTON

    no_button = ConfirmOrderMadalWindowLocators.NO_BUTTON
    yes_button = ConfirmOrderMadalWindowLocators.YES_BUTTON
    order_number_text = CurentOrderMadalWindowLocators.ORDER_NUMBER_TEXT
    view_status_button = CurentOrderMadalWindowLocators.VIEW_STATUS_BUTTON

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

    @allure.step('Наводимся и кликаем на элемент')
    def click_element(self, element):
        current_element = self.driver.find_element(*element)
        current_element.location_once_scrolled_into_view
        actions = ActionChains(self.driver)
        actions.move_to_element(current_element).click().perform()
    
    @allure.step('Наводимся и кликаем на элемент и выбераем нужный из dropdown')
    def click_of_dropdown_element(self, element, text):
        current_element = self.driver.find_element(*element)
        current_element.location_once_scrolled_into_view
        actions = ActionChains(self.driver)
        actions.move_to_element(current_element).click().perform()

        current_text = self.driver.find_element(*text)
        current_text.location_once_scrolled_into_view
        actions = ActionChains(self.driver)
        actions.move_to_element(current_text).click().perform()
    
    @allure.step('Получаем текст элемента')
    def get_text(self, element):
        return self.driver.find_element(*element).text
    
    @allure.step('Отправляем текст в элемент')
    def send_text(self, element, text):
        return self.driver.find_element(*element).send_keys(text)