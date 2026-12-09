from SQL_Helper import SQLHelper
from pages import MainPage, CardFormPage


def test_open_main_page(driver, wait):
    main_page = MainPage(driver, wait)
    main_page.open()
    header = main_page.get_header1_text()
    assert header == "Путешествие дня"


def test_payment_valid_card_data(driver, card_data_valid_number, wait):

    # Открытие главной
    main_page = MainPage(driver, wait)
    main_page.open()

    # Переход на форму
    payment_page = main_page.open_payment_page()

    # Проверки и заполнение
    assert payment_page.get_header2_text() == "Оплата по карте"

    payment_page.fill_card_data(card_data_valid_number)
    payment_page.submit()

    # Проверка результата
    assert payment_page.get_notification_title() == "Успешно"
    assert payment_page.get_notification_content() == "Операция одобрена Банком."

    # Проверки БД
    status = SQLHelper.get_status_payment()
    amount_payment = SQLHelper.get_amount_payment()
    assert status == "APPROVED"
    assert amount_payment == 4500000


def test_credit_valid_card_data(driver, card_data_valid_number, wait):
    main_page = MainPage(driver, wait)
    main_page.open()
    credit_page = main_page.open_credit_page()
    assert credit_page.get_header2_text() == "Кредит по данным карты"
    credit_page.fill_card_data(card_data_valid_number)
    credit_page.submit()
    assert credit_page.get_notification_title() == "Успешно"
    assert credit_page.get_notification_content() == "Операция одобрена Банком."
    status = SQLHelper.get_status_credit()
    assert status == "APPROVED"

def test_payment_declined_card_data(driver, card_data_declined_number, wait):
    main_page = MainPage(driver, wait)
    main_page.open()
    payment_page = main_page.open_payment_page()
    assert payment_page.get_header2_text() == "Оплата по карте"
    payment_page.fill_card_data(card_data_declined_number)
    payment_page.submit()
    actual_title = payment_page.get_notification_title()
    assert actual_title == "Ошибка", f"Заголовок: {actual_title}"
    actual_content = payment_page.get_notification_content()
    assert actual_content == "Ошибка! Банк отказал в проведении операции.", f"Сообщение: {actual_content}"


def test_credit_declined_card_data(driver, card_data_declined_number, wait):
    main_page = MainPage(driver, wait)
    main_page.open()
    credit_page = main_page.open_credit_page()
    assert credit_page.get_header2_text() == "Кредит по данным карты"
    credit_page.fill_card_data(card_data_declined_number)
    credit_page.submit()
    actual_title = credit_page.get_notification_title()
    assert actual_title == "Ошибка", f"Заголовок: {actual_title}"
    actual_content = credit_page.get_notification_content()
    assert actual_content == "Ошибка! Банк отказал в проведении операции.", f"Сообщение: {actual_content}"

def test_payment_random_card_data(driver, card_data_random_number, wait):
    main_page = MainPage(driver, wait)
    main_page.open()
    payment_page = main_page.open_payment_page()
    assert payment_page.get_header2_text() == "Оплата по карте"
    payment_page.fill_card_data(card_data_random_number)
    payment_page.submit()
    actual_title = payment_page.get_notification_title()
    assert actual_title == "Ошибка", f"Заголовок: {actual_title}"
    actual_content = payment_page.get_notification_content()
    assert actual_content == "Ошибка! Банк отказал в проведении операции.", f"Сообщение: {actual_content}"

def test_credit_random_card_data(driver, card_data_random_number, wait):
    main_page = MainPage(driver, wait)
    main_page.open()
    credit_page = main_page.open_credit_page()
    assert credit_page.get_header2_text() == "Кредит по данным карты"
    credit_page.fill_card_data(card_data_random_number)
    credit_page.submit()
    actual_title = credit_page.get_notification_title()
    assert actual_title == "Ошибка", f"Заголовок: {actual_title}"
    actual_content = credit_page.get_notification_content()
    assert actual_content == "Ошибка! Банк отказал в проведении операции.", f"Сообщение: {actual_content}"
