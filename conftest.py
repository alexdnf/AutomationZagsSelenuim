import os
import pytest
from faker import Faker
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.wait import WebDriverWait


@pytest.fixture
def driver():
    options = Options()
    options.add_argument("--window-size=1280,720")
    if os.getenv("CI"):
        options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")

    drv = webdriver.Chrome(options=options)
    yield drv
    drv.quit()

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