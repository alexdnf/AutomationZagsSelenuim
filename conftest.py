import os

import allure
import pytest
from faker import Faker
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.wait import WebDriverWait


@pytest.fixture
def driver(request):
    options = Options()
    options.add_argument("--window-size=1280,720")
    if os.getenv("CI"):
        options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")

    drv = webdriver.Chrome(options=options)
    yield drv
    if request.node.rep_call.failed:
        allure.attach(
            drv.get_screenshot_as_png(),
            name="failure_screenshot",
            attachment_type=allure.attachment_type.PNG,
        )
        allure.attach(
            drv.page_source,
            name="page_source",
            attachment_type=allure.attachment_type.HTML,
        )
    drv.quit()


@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)

@pytest.fixture
def wait(driver):
    return WebDriverWait(driver, 15)

@pytest.fixture
def fake():
    return Faker("ru_RU")

@pytest.fixture
def card_data_valid_number(fake) -> dict[str, str]:
    # срок действия: от сегодня до +5 лет
    expire = fake.credit_card_expire(start="now", end="+5y", date_format="%m/%y")
    month, year = expire.split("/")

    return {
        "number": "4444 4444 4444 4441",
        "month": month,                # "09"
        "year": year,                  # "28"
        "holder": fake.first_name() + " " + fake.last_name(), # "IVAN PETROV"
        "cvc": fake.credit_card_security_code(),
    }

@pytest.fixture
def card_data_declined_number(fake) -> dict[str, str]:
    # срок действия: от сегодня до +5 лет
    expire = fake.credit_card_expire(start="now", end="+5y", date_format="%m/%y")
    month, year = expire.split("/")

    return {
        "number": "4444 4444 4444 4442",
        "month": month,                # "09"
        "year": year,                  # "28"
        "holder": fake.first_name() + " " + fake.last_name(), # "IVAN PETROV"
        "cvc": fake.credit_card_security_code(),
    }

@pytest.fixture
def card_data_random_number(fake) -> dict[str, str]:
    # срок действия: от сегодня до +5 лет
    expire = fake.credit_card_expire(start="now", end="+5y", date_format="%m/%y")
    month, year = expire.split("/")

    return {
        "number": fake.numerify("#### #### #### ####"),
        "month": month,                # "09"
        "year": year,                  # "28"
        "holder": fake.first_name() + " " + fake.last_name(), # "IVAN PETROV"
        "cvc": fake.credit_card_security_code(),
    }