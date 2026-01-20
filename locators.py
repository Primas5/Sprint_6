import random

from selenium.webdriver.common.by import By
from data import DATA

class StarterPageLocators: # Стартовая страница
    SCOOTER_IMAGE = (By.XPATH, ".//img[@alt='Scooter']")
    YANDEX_IMAGE = (By.XPATH, ".//img[@alt='Yandex']")

    FIRST_QUESTION = (By.XPATH, ".//div[@id='accordion__heading-0']")
    FIRST_ANSWER = (By.XPATH, ".//div[@id='accordion__panel-0']/p")
    SECOND_QUESTION = (By.XPATH, ".//div[@id='accordion__heading-1']")
    SECOND_ANSWER = (By.XPATH, ".//div[@id='accordion__panel-1']/p")
    THIRD_QUESTION = (By.XPATH, ".//div[@id='accordion__heading-2']")
    THIRD_ANSWER = (By.XPATH, ".//div[@id='accordion__panel-2']/p")
    FOURTH_QUESTION = (By.XPATH, ".//div[@id='accordion__heading-3']")
    FOURTH_ANSWER = (By.XPATH, ".//div[@id='accordion__panel-3']/p")
    FIFTH_QUESTION = (By.XPATH, ".//div[@id='accordion__heading-4']")
    FIFTH_ANSWER = (By.XPATH, ".//div[@id='accordion__panel-4']/p")
    SIXTH_QUESTION = (By.XPATH, ".//div[@id='accordion__heading-5']")
    SIXTH_ANSWER = (By.XPATH, ".//div[@id='accordion__panel-5']/p")
    SEVENTH_QUESTION = (By.XPATH, ".//div[@id='accordion__heading-6']")
    SEVENTH_ANSWER = (By.XPATH, ".//div[@id='accordion__panel-6']/p")
    EIGHTH_QUESTION = (By.XPATH, ".//div[@id='accordion__heading-7']")
    EIGHTH_ANSWER = (By.XPATH, ".//div[@id='accordion__panel-7']/p")

    FIRST_ORDER_BUTTON = (By.XPATH, ".//button[text()='Статус заказа']/../button[text()='Заказать']")
    SECOND_ORDER_BUTTON = (By.XPATH, ".//div[text()='Когда аренда заканчивается']/../../../*/button[text()='Заказать']")
    

    STATUS_BUTTON = (By.XPATH, ".//button[text()='Статус заказа']")

class OrderFirstPageLocators:
    ENTER_FIRST_NAME_FIELD = (By.XPATH, ".//input[@placeholder='* Имя']")
    ENTER_LAST_NAME_FIELD = (By.XPATH, ".//input[@placeholder='* Фамилия']")
    ENTER_ADRESS_FIELD = (By.XPATH, ".//input[@placeholder='* Адрес: куда привезти заказ']")
    SELECT_SUBWAY_FIELD = (By.XPATH, ".//input[@placeholder='* Станция метро']")
    SUBWAY_FIELD_TEXT = (By.XPATH, f".//div[text()='{DATA.DATA_ORDER1['stantion']}']")
    ENTER_PHONE_NUMBER_FIELD = (By.XPATH, ".//input[@placeholder='* Телефон: на него позвонит курьер']")
    NEXT_BUTTON = (By.XPATH, ".//button[text()='Далее']")

class OrderSecondPageLocators:
    DATE_PICKER_DESTINATION_DATE_FIELD = (By.XPATH, ".//input[@placeholder='* Когда привезти самокат']")
    DAY_DESTINATION_DATE = (By.XPATH, f".//div[text()='{DATA.DATA_ORDER2['day']}']")
    DROPDOWN_RENT_DAYS_FIELD = (By.XPATH, ".//div[text()='* Срок аренды']")
    RENT_DAYS = (By.XPATH, f".//div[text()='{DATA.DATA_ORDER2['days_of_rent']}']")
    CHECKBOX_COLOUR_FIELD = (By.XPATH, ".//div[text()='Цвет самоката']/..")
    COLOUR = (By.XPATH, f".//label[text()='{DATA.DATA_ORDER2['color_of_scooter']}']")
    ENTER_COMMENT_FIELD = (By.XPATH, ".//input[@placeholder='Комментарий для курьера']")
    BACK_BUTTON = (By.XPATH, ".//button[text()='Назад']")
    ORDER_BUTTON = (By.XPATH, ".//button[text()='Назад']/../button[text()='Заказать']")

class ConfirmOrderMadalWindowLocators:
    NO_BUTTON = (By.XPATH, ".//button[text()='Нет']")
    YES_BUTTON = (By.XPATH, ".//button[text()='Да']")

class CurentOrderMadalWindowLocators:
    ORDER_NUMBER_TEXT = (By.XPATH, ".//div[text()='Заказ оформлен']")
    VIEW_STATUS_BUTTON = (By.XPATH, ".//button[text()='Посмотреть статус']")
