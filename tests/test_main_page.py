import allure
import pytest

from pages.main_page import MainPage
from helpers import *

from data import DATA

@allure.title('Тесты на проверку вопросов')
@allure.description('В данном тесте проводится проверка всех вопросов и ответов на них, а также редирект на dzen.ru')
class TestMainPage:

    @allure.title('Проверка ответов на вопросы')
    @pytest.mark.parametrize('num', [0, 1, 2, 3, 4, 5, 6, 7])
    def test_questions(self, num, driver):

        # создай объект класса главной страницы приложения
        home_page = MainPage(driver)

        # перешли на страницу тестового приложения
        home_page.open_test_url()

        # дождись загрузки главной страницы
        home_page.wait_for_main_page_load()

        # получаем текст ответа
        answer = home_page.get_answer_text(num)

        # проверяем ответ
        assert answer == DATA.DATA_ANSWER[num]

    @allure.title('Проверка редиректа на Яндекс.Дзен')
    def test_redirect(self, driver):
        home_page = MainPage(driver)

        home_page.open_test_url()

        original_window = home_page.get_current_window_handle()

        assert len(home_page.get_window_handles()) == 1

        home_page.click_yandex_image()

        home_page.wait_for_number_of_windows_to_be(2)

        for window_handle in home_page.get_window_handles():
            if window_handle != original_window:
                home_page.switch_to_window(window_handle)
                break

        home_page.wait_for_title_is(DATA.DATA_EXPECTED_DZEN_TITLE)

        link = home_page.get_current_url()

        assert DATA.DATA_EXPECTED_DZEN_URL in link
