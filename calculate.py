VIP_DISCOUNT = 0.20
NEW_CUSTOMER_DISCOUNT = 0.05
VALID_CUSTOMER_TYPES = {"vip", "new", "regular"}

def calculate_discount(price: float, customer_type: str) -> float:
    if price < 0:
        raise ValueError("Цена не может быть отрицательной")
    if customer_type not in VALID_CUSTOMER_TYPES:
        raise ValueError(f"Неизвестный тип клиента: {customer_type}")
    if customer_type == "vip":
        return price * (1 - VIP_DISCOUNT)
    if customer_type == "new":
        return price * (1 - NEW_CUSTOMER_DISCOUNT)
    return price
