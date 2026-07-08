def calculate_late_fee(overdue_days: int) -> int:
    """延滞日数から延滞料金を計算する．"""
    if overdue_days <= 0:
        return 0

    return overdue_days * 100
