from selenium.webdriver.chrome.webdriver import WebDriver
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class MainPage:

    _CREDIT_BUTTON = (By.XPATH, "//button[normalize-space(.)='Купить в кредит']")
    _PAYMENT_BUTTON = (By.XPATH, "//button[normalize-space(.)='Купить']")


    def __init__(self, driver: WebDriver, wait: WebDriverWait):
        self.driver = driver
        self.wait = wait

        # Локаторы
        self.main_header_locator = (
            By.XPATH,
            "//*[contains(@class, 'heading') and normalize-space(.)='Путешествие дня']",
        )

    def open(self):
        self.driver.get("http://localhost:8080/")
        self.wait.until(EC.visibility_of_element_located(self.main_header_locator))

    def get_header1_text(self) -> str:
        return self.wait.until(EC.visibility_of_element_located(self.main_header_locator)).text

    def open_credit_page(self):
        self.wait.until(EC.element_to_be_clickable(self._CREDIT_BUTTON)).click()
        return CardFormPage(self.driver, self.wait)

    def open_payment_page(self):
        self.wait.until(EC.element_to_be_clickable(self._PAYMENT_BUTTON)).click()
        return CardFormPage(self.driver, self.wait)




class CardFormPage:
#    URL = "http://localhost:8080/"

    # --- Локаторы ---
    _INPUT_CONTROLS_SELECTOR = (By.CSS_SELECTOR, ".input__control")
    _ERROR_MESSAGE_FIELD_SELECTOR = (By.CSS_SELECTOR, ".input__sub")

    # XPath для 3-го заголовка (.heading) в документе
    _FORM_HEADER = (By.XPATH, "(//*[contains(@class, 'heading')])[3]")

    _SUBMIT_BUTTON = (By.XPATH, "//button[contains(., 'Продолжить')]")

    _SUCCESS_NOTIFICATION = (By.XPATH, "//*[normalize-space(.)='Операция одобрена Банком.']")
    _DECLINE_NOTIFICATION = (By.XPATH, "//*[normalize-space(.)='Ошибка! Банк отказал в проведении операции.']")

    def __init__(self, driver: WebDriver, wait: WebDriverWait):
        self.driver = driver
        self.wait = wait

    # --- Вспомогательный метод для получения n-го поля ---
    def _get_input(self, index: int) -> "WebElement":
        elements = self.wait.until(EC.presence_of_all_elements_located(self._INPUT_CONTROLS_SELECTOR))
        return elements[index]

    def _get_error(self, index: int) -> "WebElement":
        elements = self.wait.until(EC.presence_of_all_elements_located(self._ERROR_MESSAGE_FIELD_SELECTOR))
        return elements[index]

    # --- Действия (с неявными ожиданиями внутри) ---
    def submit(self):
        self.wait.until(EC.element_to_be_clickable(self._SUBMIT_BUTTON)).click()


    def fill_card_data(self, data: dict):
        if "number" in data:
            field = self._get_input(0)
            field.clear()
            field.send_keys(data["number"])
        if "month" in data:
            field = self._get_input(1)
            field.clear()
            field.send_keys(data["month"])
        if "year" in data:
            field = self._get_input(2)
            field.clear()
            field.send_keys(data["year"])
        if "holder" in data:
            field = self._get_input(3)
            field.clear()
            field.send_keys(data["holder"])
        if "cvc" in data:
            field = self._get_input(4)
            field.clear()
            field.send_keys(data["cvc"])

    # --- Геттеры для проверок в тестах ---
    def get_header2_text(self) -> str:
        return self.wait.until(EC.visibility_of_element_located(self._FORM_HEADER)).text

    def get_success_notification_text(self) -> str:
        return self.wait.until(EC.visibility_of_element_located(self._SUCCESS_NOTIFICATION)).text

    def get_decline_notification_text(self) -> str:
        return self.wait.until(EC.visibility_of_element_located(self._DECLINE_NOTIFICATION)).text

    def get_field_error_text(self, field_index: int) -> str:
        return self._get_error(field_index).text