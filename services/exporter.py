# Модуль формирования сводного отчета по выручке (Версия 1.2.1)
from services.calculator import calculate_order_total

def generate_revenue_report(orders: list) -> dict:
    """
    Формирует сводный отчет по завершенным заказам.
    По ТЗ: учитываются только заказы со статусом 'completed'.
    """
    total_revenue = 0.0
    valid_orders_count = 0

    for order in orders:
        # ИСПРАВЛЕНИЕ 2: Фильтруем отмененные заказы
        if order.get("status") != "completed":
            continue
            
        try:
            # ИСПРАВЛЕНИЕ 3: Обрабатываем пустые заказы и отрицательные цены
            order_sum = calculate_order_total(order)
            total_revenue += order_sum
            valid_orders_count += 1
        except ValueError:
            # Пропускаем заказы с некорректной ценой
            continue

    # ИСПРАВЛЕНИЕ 3: Защита от ZeroDivisionError
    average_check = (total_revenue / valid_orders_count) if valid_orders_count > 0 else 0.0

    return {
        "orders_processed": valid_orders_count,
        "total_revenue": round(total_revenue, 2),
        "average_check": round(average_check, 2)
    }
