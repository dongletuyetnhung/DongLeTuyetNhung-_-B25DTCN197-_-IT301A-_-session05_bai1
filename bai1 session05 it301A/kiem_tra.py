import subprocess
import sys

from tich_diem import (
    add_bill,
    count_big,
    largest,
    make_bills,
    tier,
    total_points,
)


def run_tests():
    
    assert total_points([]) == 0
    assert count_big([], 50000) == 0
    assert largest([]) is None

    single_bill = [10000]
    assert total_points(single_bill) == 1
    assert count_big(single_bill, 10000) == 1
    assert largest(single_bill) == 10000

    
    assert total_points([9999]) == 0
    assert total_points([10000]) == 1

    
    bills = make_bills()
    snapshot = list(bills)
    pts = total_points(bills)
    assert pts == 51
    assert tier(pts) == "Bạc"
    assert count_big(bills, 60000) == 4
    assert largest(bills) == 210000
    assert bills == snapshot

    
    added = add_bill(bills, 95000)
    assert added == 95000
    assert bills[-1] == 95000
    assert total_points(bills) == 60

   
    for bad_amount in [999, 5000001, -1000, 12.5, True, "95000"]:
        try:
            add_bill(bills, bad_amount)
            assert False, f"Ky vong loi so tien {bad_amount}"
        except ValueError as err:
            assert str(err) == "Số tiền phải là số nguyên từ 1.000 đến 5.000.000."

    for bad_threshold in [0, -5, 10.5, False, "60000"]:
        try:
            count_big(bills, bad_threshold)
            assert False, f"Ky vong loi nguong {bad_threshold}"
        except ValueError as err:
            assert str(err) == "Ngưỡng phải là số nguyên dương."

    
    assert tier(0) == "Thành viên"
    assert tier(50) == "Bạc"
    assert tier(100) == "Vàng"
    assert tier(200) == "Kim cương"

   
    script_inputs = "\n".join(
        [
            "sai",
            "1",
            "2",
            "95000",
            "2",
            "500",
            "3",
            "60000",
            "3",
            "0",
            "4",
            "5",
        ]
    ) + "\n"

    proc = subprocess.run(
        [sys.executable, "main.py"],
        input=script_inputs,
        text=True,
        encoding="utf-8",
        capture_output=True,
        check=True,
    )
    out = proc.stdout
    assert "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5." in out
    assert "Điểm: 51 - Hạng: Bạc" in out
    assert "Đã thêm hóa đơn 95.000đ. Điểm mới: 60." in out
    assert "Lỗi: Số tiền phải là số nguyên từ 1.000 đến 5.000.000." in out
    assert "Có 4 hóa đơn từ 60.000đ trở lên." in out
    assert "Lỗi: Ngưỡng phải là số nguyên dương." in out
    assert "Hóa đơn lớn nhất: 210.000đ" in out
    assert "Cảm ơn quý khách. Hẹn gặp lại!." in out

    print("Tat ca 7 muc kiem tra deu dat!")


if __name__ == "__main__":
    run_tests()