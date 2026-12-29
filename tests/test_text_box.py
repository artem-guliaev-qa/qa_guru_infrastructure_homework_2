import allure
import pytest

from pages.text_box_page import TextBoxPage


@allure.epic("Страница c данными")
@allure.feature("Ввод данных")
class TestTextBox:
    @pytest.mark.parametrize(
        "permanent_address",
        ["г. Самара, ул. Печерская, д. 55", "г. Москва, ул. Иванова, д. 2"],
        ids=[
            "P_ADDRESS:г. Самара, ул. Печерская, д. 55",
            "P_ADDRESS:г. Москва, ул. Иванова, д. 2",
        ],
    )
    @pytest.mark.parametrize(
        "current_address",
        ["г. Москва, ул. Иванова, д. 2", "г. Самара, ул. Печерская, д. 55"], ids=[
            "C_ADDRESS:г. Москва, ул. Иванова, д. 2",
            "C_ADDRESS:г. Самара, ул. Печерская, д. 55",
        ],
    )
    @pytest.mark.parametrize(
        "user_email", ["test_1111@mail.com", "test_222@mail.com"],

        ids=[
            "EMAIL:test_1111@mail.com",
            "EMAIL:test_222@mail.com",
        ],
    )
    @pytest.mark.parametrize(
        "user_name", ["Oleg", "Petr"], ids=[
            "NAME:Oleg",
            "NAME:Petr",
        ], )
    @allure.story("Ввод валидных данных в форму")
    @allure.title("Вариации ввода валидных данных в форму")
    @allure.severity(allure.severity_level.NORMAL)
    def test_text_box(
        self,
        browser, user_name, user_email, current_address,
        permanent_address,
    ):
        page = TextBoxPage(browser)
        page.fill_full_name(user_name)
        page.fill_email(user_email)
        page.fill_current_address(current_address)
        page.fill_permanent_address(permanent_address)

        page.submit_click()

        output_text = page.output_box()
        assert user_name in output_text
        assert user_email in output_text
        assert current_address in output_text
        assert permanent_address in output_text
