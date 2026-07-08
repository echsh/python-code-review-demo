from latefee import calculate_late_fee


def test_no_overdue_fee() -> None:
    assert calculate_late_fee(0, False) == 0


def test_three_days_fee() -> None:
    assert calculate_late_fee(3, False) == 300


def test_student_three_days_fee() -> None:
    assert calculate_late_fee(3, True) == 150
