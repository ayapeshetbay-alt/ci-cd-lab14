def add(a: float, b: float) -> float:
    return a + b


def subtract(a: float, b: float) -> float:
    return a - b


def multiply(a: float, b: float) -> float:
    return a * b


def divide(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("Деление на ноль невозможно")
    return a / b


def calculate_discount(price: float, discount_percent: float) -> float:
    if price < 0:
        raise ValueError("Цена не может быть отрицательной")
    if not (0 <= discount_percent <= 100):
        raise ValueError("Скидка должна быть в диапазоне от 0 до 100%")
    return round(price * (1 - discount_percent / 100), 2)
