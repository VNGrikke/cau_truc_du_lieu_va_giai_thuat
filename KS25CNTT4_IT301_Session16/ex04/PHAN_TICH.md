# Phân tích và thiết kế Lotte Cinema Ticket Gate CLI

## 1. Input và Output

Các hàm nghiệp vụ nhận dữ liệu và trả kết quả hoặc phát sinh ValueError. Chỉ main.py đọc và in dữ liệu. Mã vé được bỏ khoảng trắng hai đầu và chuyển sang chữ hoa.

| Chức năng | Input | Output hợp lệ |
|---|---|---|
| Quét vé | Mã vé, tickets, scanned | Trả ghế, in Mời vào, ghế F07. |
| Hoàn vé | Mã vé, tickets, scanned | Trả ghế, in Đã hoàn vé, ghế H10 được mở bán lại. |
| Thống kê 1 | tickets, scanned | Đã vào k/n khách |
| Thống kê 2 | tickets, scanned | Chưa vào: mã (ghế), theo thứ tự bán; không có nếu danh sách rỗng |
| Thoát | Chọn 4 | Đã vào k/n khách. Đóng cửa phòng chiếu! |

| Trường hợp | Thông báo |
|---|---|
| Quét lại vé | Vé <MÃ> đã quét, ghế <ghế> |
| Quét hoặc hoàn vé lạ, vé đã hoàn | Vé không thuộc suất chiếu này: <MÃ> |
| Hoàn vé đã quét | Vé đã quét, không hoàn được |
| Menu phụ sai | Lựa chọn không hợp lệ. |
| Menu chính sai | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4. |

CLI thêm tiền tố Lỗi: cho lỗi nghiệp vụ và tiếp tục menu. Hoàn vé xóa mã khỏi suất chiếu, vì vậy tổng số vé giảm. Ghế có thể được mở bán lại ở hệ thống bán vé.

## 2. Luồng chương trình

1. Khởi tạo tickets bằng make_show() và scanned bằng set().
2. Quét: chuẩn hóa mã, kiểm tra mã có trong tickets. Nếu không có thì báo lỗi. Nếu mã trong scanned thì báo lỗi kèm ghế. Nếu hợp lệ, thêm mã vào scanned và trả ghế.
3. Hoàn: chuẩn hóa mã, kiểm tra tồn tại và trạng thái đã quét. Nếu hợp lệ, xóa mã khỏi tickets và trả ghế.
4. Thống kê: lựa chọn 1 lấy kích thước hai cấu trúc. Lựa chọn 2 duyệt tickets theo thứ tự bán và lấy các mã không thuộc scanned.
5. Bắt ValueError và tiếp tục menu. Lựa chọn 4 hoặc hết đầu vào in thống kê và kết thúc.

## 3. Sau từng thao tác

Bảng gồm phần đầu màn hình mẫu và các lượt trong kịch bản kiểm tra.

| Thao tác | scanned | Số vé của suất | Kết quả |
|---|---|---:|---|
| Khởi tạo | {} | 8 | Sẵn sàng |
| Quét LT1001 | {LT1001} | 8 | Mời vào, ghế F07. |
| Quét lt1001 | {LT1001} | 8 | Vé LT1001 đã quét, ghế F07 |
| Quét LT2001 | {LT1001} | 8 | Vé không thuộc suất chiếu này: LT2001 |
| Quét lt1003 | {LT1001, LT1003} | 8 | Mời vào, ghế G01. |
| Hoàn LT1005 | {LT1001, LT1003} | 7 | Đã hoàn vé, ghế H10 được mở bán lại. |
| Hoàn LT1003 | {LT1001, LT1003} | 7 | Vé đã quét, không hoàn được |
| Thống kê 1 | {LT1001, LT1003} | 7 | Đã vào 2/7 khách |
| Thống kê 2 | {LT1001, LT1003} | 7 | Chưa vào: LT1002, LT1004, LT1006, LT1007, LT1008 theo thứ tự bán |
| Chọn 9 ở menu phụ | {LT1001, LT1003} | 7 | Lựa chọn không hợp lệ. |
| Quét LT1005 | {LT1001, LT1003} | 7 | Vé không thuộc suất chiếu này: LT1005 |
| Chọn 8 ở menu chính | {LT1001, LT1003} | 7 | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4. |
| Thoát | {LT1001, LT1003} | 7 | Đã vào 2/7 khách. Đóng cửa phòng chiếu! |

Nếu quét hết vé còn lại, danh sách chưa vào rỗng và CLI in Chưa vào: không có. Hoàn vé đã quét bị từ chối nên số khách đã vào giữ nguyên.

## 4. Dict, set và Big-O

Dict tickets ánh xạ mã vé tới ghế, giữ thứ tự bán khi duyệt và cho phép tra hoặc xóa theo mã. Set scanned lưu mã đã quét và kiểm tra thành viên nhanh. Không duyệt toàn bộ vé khi quét.

Với n vé còn trong suất, thời gian trung bình của scan và refund là O(1) theo kích thước suất chiếu. not_arrived duyệt n vé nên tốn O(n) thời gian và tối đa O(n) bộ nhớ kết quả. arrived_line dùng len trên hai cấu trúc nên là O(1). Việc chuẩn hóa mã phụ thuộc độ dài chuỗi nhập.
