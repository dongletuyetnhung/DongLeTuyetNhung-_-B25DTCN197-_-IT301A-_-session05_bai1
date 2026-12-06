# Phân tích và thiết kế: thẻ thành viên Highlands

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem lịch sử và điểm | Không nhập | In từng hóa đơn kèm số thứ tự, cuối cùng in `Điểm: <p> - Hạng: <hạng>` | Lịch sử rỗng: `Chưa có hóa đơn nào.` |
| 2. Thêm hóa đơn | Số tiền (`int`, từ `1.000` đến `5.000.000`) | `Đã thêm hóa đơn <tiền>đ. Điểm mới: <p>.` | Số tiền sai hoặc ngoài khoảng: `Lỗi: Số tiền phải là số nguyên từ 1.000 đến 5.000.000.` |
| 3. Đếm hóa đơn lớn | Ngưỡng (`int > 0`) | `Có <k> hóa đơn từ <ngưỡng>đ trở lên.` | Ngưỡng `<= 0` hoặc không phải số nguyên: `Lỗi: Ngưỡng phải là số nguyên dương.` |
| 4. Hóa đơn lớn nhất | Không nhập | `Hóa đơn lớn nhất: <tiền>đ` | Lịch sử rỗng: `Chưa có hóa đơn nào.` |
| 5. Thoát & Menu | Lựa chọn (`str` từ `1` đến `5`) | Chọn `5`: `Cảm ơn quý khách. Hẹn gặp lại!.` | Nhập sai menu: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình
1. Khởi tạo bills = make_bills().
2. Vòng lặp hiển thị menu 5 chức năng và đọc lựa chọn từ người dùng.
3. Nếu lựa chọn không nằm trong `1`–`5`, in thông báo lỗi menu và quay lại bước 2.
4. Thực hiện chức năng tương ứng:
   - Chọn `1`: kiểm tra rỗng; nếu có hóa đơn thì in danh sách, tính `total_points(bills)` và gọi `tier()` để in điểm cùng hạng thẻ.
   - Chọn `2`: nhập số tiền, kiểm tra hợp lệ (`1.000`–`5.000.000`), thêm vào cuối `bills` và in điểm mới.
   - Chọn `3`: nhập ngưỡng nguyên dương, gọi `count_big(bills, threshold)` và in số lượng.
   - Chọn `4`: gọi `largest(bills)`, nếu `None` thì báo rỗng, ngược lại in hóa đơn lớn nhất.
   - Chọn `5`: in lời chào tạm biệt và thoát vòng lặp.

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| total_points | Danh sách rỗng (`not bills`) trả về `0` | `(bills[0] // 10000) + total_points(bills[1:])` | Mỗi bước cắt bỏ phần tử đầu nên độ dài giảm 1, chắc chắn về `[]` |
| count_big | Danh sách rỗng (`not bills`) trả về `0` | `(1 if bills[0] >= threshold else 0) + count_big(bills[1:], threshold)` | Độ dài danh sách giảm 1 sau mỗi lần gọi nên sẽ chạm `[]` |
| largest | Rỗng trả về `None`; còn 1 phần tử trả về `bills[0]` | So sánh `bills[0]` với kết quả của `largest(bills[1:])` | Danh sách thu ngắn dần mỗi bước cho đến khi còn 1 phần tử |

Chuỗi lời gọi của total_points([45000, 120000, 59000]):
`total_points([45000, 120000, 59000])` -> `4 + total_points([120000, 59000])` -> `4 + (12 + total_points([59000]))` -> `4 + (12 + (5 + total_points([])))` -> `4 + (12 + (5 + 0))` = `21`.

## 4. Hội viên có 5.000 hóa đơn
Nếu hội viên có `5.000` hóa đơn, hàm đệ quy sẽ gọi lồng nhau khoảng `5.000` tầng, vượt quá giới hạn đệ quy mặc định của Python (`sys.getrecursionlimit()` thường là `1.000`) nên chương trình sẽ dừng và báo lỗi `RecursionError`.