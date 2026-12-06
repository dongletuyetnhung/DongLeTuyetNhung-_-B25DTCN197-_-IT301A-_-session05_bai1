from tich_diem import (
    add_bill,
    count_big,
    format_vnd,
    largest,
    make_bills,
    tier,
    total_points,
    validate_bill_amount,
    validate_threshold,
)


def _print_menu():
    print("===== HIGHLANDS COFFEE - THẺ THÀNH VIÊN =====")
    print("1. Xem lịch sử và điểm")
    print("2. Thêm hóa đơn")
    print("3. Đếm hóa đơn lớn")
    print("4. Hóa đơn lớn nhất")
    print("5. Thoát")


def _parse_int_strict(raw_text, error_message):
    cleaned = raw_text.strip()
    if not cleaned:
        raise ValueError(error_message)
    if cleaned.startswith("+"):
        cleaned = cleaned[1:]
    if not cleaned.isdigit():
        raise ValueError(error_message)
    return int(cleaned)


def _handle_view_history(bills):
    if not bills:
        print("Chưa có hóa đơn nào.")
        return

    for idx, amount in enumerate(bills, start=1):
        print(f"{idx}. {format_vnd(amount)}")

    points = total_points(bills)
    rank = tier(points)
    print(f"Điểm: {points} - Hạng: {rank}")


def _handle_add_bill(bills):
    raw_amount = input("Số tiền hóa đơn (đồng): ")
    try:
        parsed = _parse_int_strict(
            raw_amount, "Số tiền phải là số nguyên từ 1.000 đến 5.000.000."
        )
        valid_amount = validate_bill_amount(parsed)
        add_bill(bills, valid_amount)
        new_points = total_points(bills)
        print(f"Đã thêm hóa đơn {format_vnd(valid_amount)}. Điểm mới: {new_points}.")
    except ValueError as err:
        print(f"Lỗi: {err}")


def _handle_count_big(bills):
    raw_threshold = input("Ngưỡng (đồng): ")
    try:
        parsed = _parse_int_strict(raw_threshold, "Ngưỡng phải là số nguyên dương.")
        valid_threshold = validate_threshold(parsed)
        matched_count = count_big(bills, valid_threshold)
        print(
            f"Có {matched_count} hóa đơn từ {format_vnd(valid_threshold)} trở lên."
        )
    except ValueError as err:
        print(f"Lỗi: {err}")


def _handle_largest(bills):
    max_bill = largest(bills)
    if max_bill is None:
        print("Chưa có hóa đơn nào.")
        return
    print(f"Hóa đơn lớn nhất: {format_vnd(max_bill)}")


def run():
    bills = make_bills()
    while True:
        _print_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice not in {"1", "2", "3", "4", "5"}:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
            continue

        if choice == "1":
            _handle_view_history(bills)
        elif choice == "2":
            _handle_add_bill(bills)
        elif choice == "3":
            _handle_count_big(bills)
        elif choice == "4":
            _handle_largest(bills)
        elif choice == "5":
            print("Cảm ơn quý khách. Hẹn gặp lại!.")
            break


if __name__ == "__main__":
    run()