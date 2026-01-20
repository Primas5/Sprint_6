import allure

from locators import OrderFirstPageLocators,OrderSecondPageLocators,ConfirmOrderMadalWindowLocators,CurentOrderMadalWindowLocators
from pages.base_page import BasePage

class OrderPage(BasePage):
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

    @allure.step('Заполняем первый шаг формы заказа')
    def fill_first_step(self, first_name, last_name, adress, phone):
        self.wait_for_element_visible(self.enter_first_name_field)
        self.send_text(self.enter_first_name_field, first_name)
        self.send_text(self.enter_last_name_field, last_name)
        self.send_text(self.enter_adress_field, adress)
        self.click_of_dropdown_element(self.select_subway_field, self.subway_field_text)
        self.send_text(self.enter_phone_number_field, phone)
        self.click_element(self.next_button)

    @allure.step('Заполняем второй шаг формы заказа')
    def fill_second_step(self, comment):
        self.click_of_dropdown_element(self.date_picker_destination_date_field, self.day_destination_date)
        self.click_of_dropdown_element(self.dropdown_rent_days_field, self.rent_days)
        self.click_element(self.colour)
        self.send_text(self.enter_comment_field, comment)
        self.click_element(self.order_button)

    @allure.step('Подтверждаем заказ')
    def confirm_order(self):
        self.wait_for_element_visible(self.yes_button)
        self.click_element(self.yes_button)

    @allure.step('Получаем текст подтверждения заказа')
    def get_order_confirmation_text(self):
        return self.get_text(self.order_number_text)

    @allure.step('Просматриваем статус заказа')
    def view_order_status(self):
        self.click_element(self.view_status_button)
