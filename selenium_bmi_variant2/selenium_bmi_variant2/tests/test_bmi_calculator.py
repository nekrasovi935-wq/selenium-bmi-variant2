import pytest
from pages.bmi_calculator_page import BmiCalculatorPage


@pytest.fixture
def page(driver):
    return BmiCalculatorPage(driver).open()


@pytest.mark.parametrize(
    "height, weight, expected_bmi",
    [
        (1.70, 60, 20.8),
        (1.75, 70, 22.9),
        (1.80, 80, 24.7),
        (1.65, 50, 18.4),
        (1.60, 70, 27.3),
    ],
)
def test_metric_bmi_calculation(page, height, weight, expected_bmi):
    page.select_metric_units()
    page.enter_metric_height(height).enter_metric_weight(weight).calculate()
    result = page.get_result()
    assert str(expected_bmi) in result or float(result.split("BMI =")[1].split()[0]) == pytest.approx(expected_bmi, abs=0.1)


def test_imperial_bmi_calculation(page):
    page.select_us_units()
    page.enter_feet(5).enter_inches(9).enter_pounds(160).calculate()
    result = page.get_result()
    assert "BMI =" in result
    assert "23" in result


@pytest.mark.parametrize(
    "weight, category",
    [
        (45.0, "Severe Thinness"),
        (53.0, "Mild Thinness"),
        (65.0, "Normal"),
        (80.0, "Overweight"),
        (95.0, "Obese Class I"),
        (105.0, "Obese Class II"),
        (120.0, "Obese Class III"),
    ],
)
def test_bmi_categories(page, weight, category):
    page.select_metric_units()
    page.enter_metric_height(1.70).enter_metric_weight(weight).calculate()
    assert category.lower() in page.get_result().lower()


@pytest.mark.parametrize("height, weight", [(0, 60), (1.7, 0), (-1.7, 60), (1.7, -60)])
def test_boundary_and_invalid_numeric_values(page, height, weight):
    page.select_metric_units()
    page.enter_metric_height(height).enter_metric_weight(weight).calculate()
    result = page.get_result().lower()
    assert "bmi" in result or "error" in result or "valid" in result


def test_empty_fields(page):
    page.select_metric_units()
    page.enter_metric_height("").enter_metric_weight("")
    page.calculate()
    result = page.get_result().lower()
    assert "bmi" in result or "error" in result or "valid" in result


def test_letters_are_not_accepted(page):
    page.select_metric_units()
    page.enter_metric_height("abc")
    value = page.get_value(BmiCalculatorPage.HEIGHT_METERS_INPUT)
    assert value == "" or value.replace(".", "", 1).isdigit()


def test_very_long_number(page):
    page.select_metric_units()
    page.enter_metric_height("9" * 100)
    value = page.get_value(BmiCalculatorPage.HEIGHT_METERS_INPUT)
    assert len(value) <= 100


def test_clear_button(page):
    page.select_metric_units()
    page.enter_metric_height(1.75).enter_metric_weight(70)
    page.clear()
    assert page.get_value(BmiCalculatorPage.HEIGHT_METERS_INPUT) == ""
    assert page.get_value(BmiCalculatorPage.KILOGRAMS_INPUT) == ""
