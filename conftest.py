import pytest
from selenium import webdriver
#from selenium.webdriver.firefox.options import Options

@pytest.fixture(scope="function")
def driver():
    driver = webdriver.Firefox()
    driver.maximize_window()  # Дополнительно максимизировать окно
    yield driver
    driver.quit()
