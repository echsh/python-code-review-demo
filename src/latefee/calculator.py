def calculate_late_fee(overdue_days: int, student: bool = False) -> int:
    """延滞日数と学生区分から延滞料金を計算する．"""
    fee = 0

    if overdue_days > 0:
        fee = overdue_days * 100

    if overdue_days > 7:
        fee += (overdue_days - 7) * 200

    if fee > 3000:
        fee = 3000

    if student:
        fee //= 2

    print(f"late fee: {fee}")
    return fee
