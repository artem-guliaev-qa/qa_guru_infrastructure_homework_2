import allure
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


@pytest.fixture
def browser():
    with allure.step("Create chrome driver"):
        options = Options()
        driver = webdriver.Remote(
        command_executor="https://user1:1234@selenoid.qa.guru/wd/hub",
        options=options,
    )
    with allure.step("Open text box page"):
        driver.get("https://qa-guru.github.io/one-page-form/text-box.html")
    yield driver
    with allure.step("Close chrome driver"):
        driver.quit()
