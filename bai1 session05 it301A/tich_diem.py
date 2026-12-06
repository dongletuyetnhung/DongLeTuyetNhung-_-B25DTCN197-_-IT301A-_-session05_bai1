import copy

SAMPLE_BILLS = [45000, 120000, 59000, 35000, 210000, 65000]


def make_bills():
    """Có sẵn: trả về bản sao danh sách hóa đơn mẫu."""
    return copy.deepcopy(SAMPLE_BILLS)


def tier(points):
    """Có sẵn: trả về hạng thẻ theo tổng điểm tích lũy."""
    if points >= 200:
        return "Kim cương"
    if points >= 100:
        return "Vàng"
    if points >= 50:
        return "Bạc"
    return "Thành viên"


def format_vnd(amount):
    """Định dạng số tiền nguyên sang dạng 45.000đ."""
    return f"{amount:,}".replace(",", ".") + "đ"


def validate_bill_amount(amount):
    """Kiểm tra số tiền hóa đơn là số nguyên từ 1.000 đến 5.000.000."""
    if isinstance(amount, bool) or not isinstance(amount, int):
        raise ValueError("Số tiền phải là số nguyên từ 1.000 đến 5.000.000.")
    if not (1000 <= amount <= 5000000):
        raise ValueError("Số tiền phải là số nguyên từ 1.000 đến 5.000.000.")
    return amount


def validate_threshold(threshold):
    """Kiểm tra ngưỡng đếm hóa đơn là số nguyên dương."""
    if isinstance(threshold, bool) or not isinstance(threshold, int) or threshold <= 0:
        raise ValueError("Ngưỡng phải là số nguyên dương.")
    return threshold


def add_bill(bills, amount):
    """Thêm hóa đơn hợp lệ vào cuối danh sách bills, không sửa đổi các phần tử cũ."""
    valid_amount = validate_bill_amount(amount)
    bills.append(valid_amount)
    return valid_amount


def total_points(bills):
    """Đệ quy (không dùng vòng lặp): tính tổng điểm của danh sách hóa đơn."""
    
    if not bills:
        return 0
   
    head_points = bills[0] // 10000
    return head_points + total_points(bills[1:])


def count_big(bills, threshold):
    """Đệ quy (không dùng vòng lặp): đếm số hóa đơn >= threshold."""
    validate_threshold(threshold)
   
    if not bills:
        return 0
    matched = 1 if bills[0] >= threshold else 0
    return matched + count_big(bills[1:], threshold)


def largest(bills):
    """Đệ quy (không dùng vòng lặp, không dùng max()): trả về hóa đơn lớn nhất hoặc None."""
   
    if not bills:
        return None
    
    if len(bills) == 1:
        return bills[0]

    rest_max = largest(bills[1:])
    if bills[0] >= rest_max:
        return bills[0]
    return rest_max