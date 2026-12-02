# Variant 2: BMI Calculator Selenium Tests

Автотесты BMI-калькулятора Calculator.net с использованием Selenium 4, pytest и Page Object.

## Структура проекта

```text
selenium_bmi_variant2/
├── pages/
│   ├── __init__.py
│   └── bmi_calculator_page.py
├── tests/
│   └── test_bmi_calculator.py
├── data/
│   └── bmi_cases.json
├── conftest.py
├── requirements.txt
└── README.md
```

## Требования

- Python 3.10 или новее
- Google Chrome
- Интернет

## Установка

Создайте виртуальное окружение:

```bash
python -m venv venv
```

Windows:

```bash
venv\Scripts\activate
```

macOS или Linux:

```bash
source venv/bin/activate
```

Установите зависимости:

```bash
pip install -r requirements.txt
```

Selenium Manager автоматически подбирает драйвер Chrome.

## Запуск

```bash
pytest -v
```

Запуск с видимым окном браузера в Windows PowerShell:

```powershell
$env:HEADLESS="false"
pytest -v
```

## Проверяемые сценарии

1. Расчёт BMI в метрической системе на пяти наборах данных.
2. Расчёт BMI в имперской системе.
3. Проверка категорий BMI: Severe Thinness, Mild Thinness, Normal, Overweight, Obese Class I, Obese Class II и Obese Class III.
4. Граничные и некорректные числовые значения: ноль и отрицательные значения.
5. Пустые поля.
6. Ввод букв в числовое поле.
7. Очень длинное число.
8. Кнопка Clear.

## Page Object

Класс `BmiCalculatorPage` содержит URL, локаторы, методы переключения систем измерения, ввода данных, запуска расчёта, очистки полей и получения результата. Ожидания выполняются через `WebDriverWait`. Проверки `assert` находятся в тестах.

## Примечание

Калькулятор является внешним сайтом. Если сайт изменит HTML-разметку или названия вкладок, локаторы в `pages/bmi_calculator_page.py` потребуется обновить.
