import allure

from selenium.webdriver.common.by import By


class TextBoxPage:
    FULL_NAME = (By.ID, 'userName')
    EMAIL = (By.ID, 'userEmail')
    CURRENT_ADDRESS = (By.ID, 'currentAddress')
    PERMANENT_ADDRESS = (By.ID, 'permanentAddress')
    SUBMIT_BUTTON = (By.ID, 'submit')
    OUTPUT_BOX = (By.ID, 'output')

    def __init__(self, driver):
        self.driver = driver
    @allure.step("Fill {full_name}")
    def fill_full_name(self, full_name):
        self.driver.find_element(*self.FULL_NAME).send_keys(full_name)

    @allure.step("Fill {email}")
    def fill_email(self, email):
        self.driver.find_element(*self.EMAIL).send_keys(email)

    @allure.step("Fill {current_address}")
    def fill_current_address(self, current_address):
        self.driver.find_element(*self.CURRENT_ADDRESS).send_keys(current_address)

    @allure.step("Fill {permanent_address}")
    def fill_permanent_address(self, permanent_address):
        self.driver.find_element(*self.PERMANENT_ADDRESS).send_keys(permanent_address)

    @allure.step("Click submit button")
    def submit_click(self):
        self.driver.find_element(*self.SUBMIT_BUTTON).click()

    @allure.step("Get output box")
    def output_box(self):
        return self.driver.find_element(*self.OUTPUT_BOX).text
