import pytest
import allure
from pages.main_page import MainPage
from pages.order_form_page import OrderFormPage

class TestOrderFlow:

    @pytest.fixture(autouse=True)
    def setup(self, driver):
        self.main = MainPage(driver)
        self.order = OrderFormPage(driver)

    @pytest.mark.parametrize(
        "name,surname,address,station,phone,comment,color,use_top_button",
        [
            ("Иван", "Иванов", "ул. Ленина, 1", "ВДНХ", "79990000001", "Оставьте у консьержа", "black", True),
            ("Анна", "Петрова", "пр. Мира, 10", "Охотный Ряд", "79990000002", "Позвоните перед доставкой", "grey", False)
        ],
        ids=[
            "order_vdnh_fixed",
            "order_okhotny_fixed"
        ]
    )
    @allure.feature("Оформление заказа")
    @allure.title("Оформить заказ: {name} {surname}, станция {station}")
    def test_order_success_flow_fixed_values(
        self,
        name,
        surname,
        address,
        station,
        phone,
        comment,
        color,
        use_top_button,
    ):
        with allure.step("1. Открыть главную и перейти к форме заказа"):
            self.main.open_main()
            if use_top_button:
                self.main.click_element(self.main.ORDER_BUTTON_TOP)
            else:
                self.main.click_element(self.main.ORDER_BUTTON_FINISH)

        with allure.step("2. Дождаться загрузки формы и заполнить первую часть"):
            self.order.wait_for_form_to_load()
            self.order.fill_name(name)
            self.order.fill_surname(surname)
            self.order.fill_address(address)
            self.order.select_station_by_text(station)
            self.order.fill_phone(phone)

        with allure.step("3. Отправить первую часть формы"):
            self.order.click_next()

        with allure.step("4. Заполнить вторую часть формы"):
            self.order.select_color_bike(color)
            self.order.fill_comment(comment)
            self.order.set_rental_period()
            self.order.set_delivery_date_today()

        with allure.step("5. Отправить заказ и дождаться модального окна подтверждения"):
            self.order.submit_order()
            self.order.confirm_order_yes()

        with allure.step("6. Дождаться модального окна и проверить наличия текста «Заказ оформлен»"):
            header = self.order.wait_for_success_modal_and_check_header()
            assert "Заказ оформлен" in header.text, "Не найден текст «Заказ оформлен» в модальном окне"
