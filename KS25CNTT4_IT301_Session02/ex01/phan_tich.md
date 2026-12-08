# Phân tích và thiết kế: GHTK Daily Orders CLI

## 1. Input / Output

| Chức năng | Input | Output thường | Bẫy và cách xử lý |
|---|---|---|---|
| 1. Xem danh sách và tổng COD | Không có; dùng danh sách hiện tại | Mỗi đơn một dòng có số thứ tự, mã, người nhận, quận và COD; cuối danh sách in `Tổng: <n> đơn, thu hộ <tổng tiền>` | Danh sách rỗng vẫn in tổng 0 đơn, thu hộ 0đ |
| 2. Thêm đơn mới | Mã, người nhận, quận, COD dạng chuỗi | Chuẩn hóa mã thành chữ hoa, cắt khoảng trắng đầu/cuối ở các trường văn bản; thêm đơn vào cuối và in `Đã thêm đơn <mã>. Hiện có <n> đơn.` | Mã trống: `Mã đơn không được để trống`; trùng mã (không phân biệt hoa thường): `Mã đơn <MÃ> đã tồn tại`; người nhận trống: `Người nhận không được để trống`; quận trống: `Quận không được để trống`; COD âm, thập phân hoặc không phải số nguyên: `Tiền thu hộ phải là số nguyên không âm`. CLI in `Lỗi: <thông báo>`; danh sách không đổi |
| 3. Tra cứu theo mã | Mã cần tìm | Duyệt tuần tự từ đầu; nếu có, in `Tìm thấy: <đơn> (đã so sánh <s> mã).` | Mã tra cứu được bỏ khoảng trắng hai đầu và đổi thành chữ hoa. Không thấy: `Không tìm thấy đơn <MÃ> (đã so sánh <s> mã).`; nếu không có mã nào khớp thì so sánh đủ n đơn |
| 4. Đếm theo quận | Tên quận | In `Quận <tên> có <k> đơn.` | So sánh không phân biệt hoa thường, bỏ khoảng trắng hai đầu. Tên quận trống: `Lỗi: Quận không được để trống` |
| 5. Thoát | Chọn `5` | In `Đã lưu ca làm việc. Tạm biệt!` rồi dừng | — |
| Menu | Chuỗi lựa chọn | Chọn `1`–`5` để chạy chức năng tương ứng | `abc`, `7`, `2.5` hoặc Enter: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi hỏi lại |

## 2. Luồng chương trình

1. Gọi `make_orders()` để tạo danh sách làm việc là bản sao dữ liệu mẫu.
2. In menu trong vòng lặp và đọc lựa chọn. Chỉ nhận chính xác một trong các chuỗi `1`, `2`, `3`, `4`, `5`.
3. Gọi chức năng tương ứng với lựa chọn 1–4. Khi thêm đơn, chuẩn hóa và kiểm tra tất cả dữ liệu trước khi thêm; nếu sai, bắt `ValueError`, in lỗi và trở lại menu.
4. Lựa chọn không hợp lệ in thông báo rồi tiếp tục vòng lặp. Lựa chọn 5 in lời chào và kết thúc.

## 3. Số lần so sánh mã khi tra cứu

Tra cứu tuyến tính lần lượt so sánh mã cần tìm với mã từng đơn, dừng ngay khi tìm thấy. Với 5 đơn mẫu:

| Vị trí mã | Số lần so sánh |
|---|---:|
| Đầu danh sách (`GH1001`) | 1 |
| Cuối danh sách (`GH1005`) | 5 |
| Không tồn tại (`GH9999`) | 5 |

Với n đơn, trường hợp tốt nhất (mã đầu tiên) là **1 bước**; xấu nhất (mã cuối hoặc không có) là **n bước**.

## 4. Big-O thời gian

| Chức năng | Big-O | Giải thích |
|---|---|---|
| 1. Xem danh sách và tổng COD | O(n) | Duyệt danh sách để in từng đơn và cộng tiền thu hộ |
| 2. Thêm đơn | O(n) | Kiểm tra trùng mã có thể phải duyệt hết n đơn; thêm cuối danh sách là O(1) trung bình |
| 3. Tra cứu mã | O(n) | Tìm tuần tự, tối đa n phép so sánh; tốt nhất O(1) |
| 4. Đếm theo quận | O(n) | Phải kiểm tra quận của từng đơn |
