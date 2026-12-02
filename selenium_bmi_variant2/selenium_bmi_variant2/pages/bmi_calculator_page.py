from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BmiCalculatorPage:
    URL = "https://www.calculator.net/bmi-calculator.html"

    US_UNITS_TAB = (By.LINK_TEXT, "US Units")
    METRIC_UNITS_TAB = (By.LINK_TEXT, "Metric Units")
    AGE_INPUT = (By.ID, "cage")
    FEET_INPUT = (By.ID, "cheightfeet")
    INCHES_INPUT = (By.ID, "cheightinch")
    POUNDS_INPUT = (By.ID, "cpound")
    HEIGHT_METERS_INPUT = (By.ID, "cheightmeter")
    KILOGRAMS_INPUT = (By.ID, "ckg")
    CALCULATE_BUTTON = (By.XPATH, "//input[@value='Calculate']")
    CLEAR_BUTTON = (By.XPATH, "//input[@value='Clear']")
    RESULT = (By.CSS_SELECTOR, "p.verybigtext")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open(self):
        self.driver.get(self.URL)
        self.wait.until(EC.presence_of_element_located(self.AGE_INPUT))
        return self

    def select_metric_units(self):
        self.wait.until(EC.element_to_be_clickable(self.METRIC_UNITS_TAB)).click()
        self.wait.until(EC.visibility_of_element_located(self.HEIGHT_METERS_INPUT))
        return self

    def select_us_units(self):
        self.wait.until(EC.element_to_be_clickable(self.US_UNITS_TAB)).click()
        self.wait.until(EC.visibility_of_element_located(self.FEET_INPUT))
        return self

    def _enter(self, locator, value):
        field = self.wait.until(EC.visibility_of_element_located(locator))
        field.clear()
        field.send_keys(str(value))
        return self

    def enter_age(self, value):
        return self._enter(self.AGE_INPUT, value)

    def enter_metric_height(self, value):
        return self._enter(self.HEIGHT_METERS_INPUT, value)

    def enter_metric_weight(self, value):
        return self._enter(self.KILOGRAMS_INPUT, value)

    def enter_feet(self, value):
        return self._enter(self.FEET_INPUT, value)

    def enter_inches(self, value):
        return self._enter(self.INCHES_INPUT, value)

    def enter_pounds(self, value):
        return self._enter(self.POUNDS_INPUT, value)

    def calculate(self):
        self.wait.until(EC.element_to_be_clickable(self.CALCULATE_BUTTON)).click()
        self.wait.until(EC.visibility_of_element_located(self.RESULT))
        return self

    def clear(self):
        self.wait.until(EC.element_to_be_clickable(self.CLEAR_BUTTON)).click()
        return self

    def get_result(self):
        return self.wait.until(EC.visibility_of_element_located(self.RESULT)).text.strip()

    def get_value(self, locator):
        return self.driver.find_element(*locator).get_attribute("value")

    def get_validation_message(self, locator):
        return self.driver.find_element(*locator).get_attribute("validationMessage")
