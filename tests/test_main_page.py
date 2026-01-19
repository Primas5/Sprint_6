import allure
import pytest

from pages.main_page import MainPage
from helpers import *
from urls import Urls
from data import DATA

@allure.title('Тесты на проверку вопросов')
@allure.description('')
class TestMainPage:

    @pytest.mark.parametrize('num', [0, 1, 2, 3, 4, 5, 6, 7])
    def test_questions(self, num, driver):
        
        # перешли на страницу тестового приложения
        driver.get(Urls.START_URL)

        # создай объект класса главной страницы приложения
        home_page = MainPage(driver)

        # дождись загрузки главной страницы
        home_page.wait_for_element_visible(home_page.scooter_image)

        # дожидаемся клика
        home_page.wait_for_element_clickable(home_page.questions[num])
        # кликаем
        home_page.click_element(home_page.questions[num])

        # дожидаемся ответа
        home_page.wait_for_element_visible(home_page.answers[num])
        # получаем текст ответа
        answer = home_page.get_text(home_page.answers[num])

        # проверяем ответ
        assert answer == DATA.DATA_ANSWER[num]

    def test_redirect(self, driver):
        driver.get(Urls.START_URL)

        home_page = MainPage(driver)

        original_window = driver.current_window_handle

        assert len(driver.window_handles) == 1

        home_page.click_element(home_page.yandex_image)

        home_page.wait_for_number_of_windows_to_be(2)

        for window_handle in driver.window_handles:
            if window_handle != original_window:
                driver.switch_to.window(window_handle)
                break
        
        home_page.wait_for_title_is("Дзен — главная новостная информационная платформа, которая помогает миллионам людей узнавать, что происходит в мире.")

        link = driver.current_url

        assert 'dzen.ru' in link