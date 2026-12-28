import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


@pytest.fixture
def browser():
    options = Options()
    driver = webdriver.Remote(
        command_executor="https://user1:1234@selenoid.qa.guru/wd/hub",
        options=options,
    )
    driver.get("https://qa-guru.github.io/one-page-form/text-box.html")
    # driver.maximize_window()
    yield driver
    driver.quit()
