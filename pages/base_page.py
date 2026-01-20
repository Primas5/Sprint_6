import allure

from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.common.action_chains import ActionChains


class BasePage:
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

    @allure.step('Отправляем текст в элемент')
    def send_text(self, element, text):
        return self.driver.find_element(*element).send_keys(text)

    @allure.step('Наводимся и кликаем на элемент и выбираем нужный из dropdown')
    def click_of_dropdown_element(self, element, text):
        current_element = self.driver.find_element(*element)
        current_element.location_once_scrolled_into_view
        actions = ActionChains(self.driver)
        actions.move_to_element(current_element).click().perform()

        current_text = self.driver.find_element(*text)
        current_text.location_once_scrolled_into_view
        actions = ActionChains(self.driver)
        actions.move_to_element(current_text).click().perform()

    @allure.step('Получаем текущий handle окна')
    def get_current_window_handle(self):
        return self.driver.current_window_handle

    @allure.step('Получаем список handles окон')
    def get_window_handles(self):
        return self.driver.window_handles

    @allure.step('Переключаемся на окно по handle')
    def switch_to_window(self, window_handle):
        self.driver.switch_to.window(window_handle)

    @allure.step('Получаем текущий URL')
    def get_current_url(self):
        return self.driver.current_url

    @allure.step('Открываем URL')
    def open_url(self, url):
        self.driver.get(url)
