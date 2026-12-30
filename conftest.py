import allure
import pytest

from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from utils import attach


@pytest.fixture
def browser():
    with allure.step("Create chrome driver"):
        options = Options()
        selenoid_capabilities = {
            "browserName": "chrome",
            "browserVersion": "160.0",
            "selenoid:options": {
                "enableVNC": True,
                "enableVideo": True,
            },
        }
        options.capabilities.update(selenoid_capabilities)
        driver = webdriver.Remote(
            command_executor="https://user1:1234@selenoid.qa.guru/wd/hub",
            options=options,
        )
    with allure.step("Open text box page"):
        driver.get("https://qa-guru.github.io/one-page-form/text-box.html")
    yield driver
    attach.screenshot(driver)
    attach.screencast(driver)
    attach.console_logs(driver)
    attach.page_source(driver)
    with allure.step("Close chrome driver"):
        driver.quit()
