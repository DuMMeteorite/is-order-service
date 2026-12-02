# Модуль расчета стоимости заказа ИС "OrderService" (Версия 1.3.0 - ВЕТКА ПРОМОКОДА)

VAT_RATE = 0.20 # НДС 20% feature

def calculate_order_total(order: dict) -> float:
    """
    Рассчитывает итоговую стоимость заказа с учетом скидки и НДС.
    По ТЗ:
    1. Скидка 10% применяется, если сумма товаров > 5000 руб.
    2. НДС 20% начисляется ПОСЛЕ применения скидки.
    3. Отрицательные цены товаров недопустимы (должно вызываться ValueError).
    4. Промокод PROMO2026 дает доп. скидку 15% при сумме от 10000 руб.
    """
    items = order.get("items", [])
    subtotal = 0.0
    for item in items:
        if item["price"] < 0:
            raise ValueError(f"Недопустимая цена товара: {item['price']}")
        subtotal += item["price"] * item["qty"]

    # ИСПРАВЛЕНИЕ 1: Сначала применяется скидка
    if subtotal > 5000:
        subtotal = subtotal * 0.90

    # Реализация промокода (новая версия 1.3.0)
    if order.get("promo") == "PROMO2026" and subtotal >= 10000:
        subtotal = subtotal * 0.85

    # Затем начисляется НДС на сумму со скидкой
    total_with_vat = subtotal * (1 + VAT_RATE)

    return round(total_with_vat, 2)
