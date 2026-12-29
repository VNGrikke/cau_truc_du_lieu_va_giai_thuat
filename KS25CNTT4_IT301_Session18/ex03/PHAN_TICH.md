# Phân tích và thiết kế Galaxy Showtimes CLI

Nguồn khởi đầu là [bài 03](https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-16-thuc-hanh-cli/bai-03). Giữ nguyên `make_shows`, `show_menu` và tệp `kiem_tra.py`.

## 1. Input / Output

| Chức năng | Input | Output khi hợp lệ | Trường hợp lỗi và biên |
|---|---|---|---|
| Xem suất | Chọn 1, sau đó chọn 1 theo giờ hoặc 2 theo ghế | Mỗi dòng gồm mã, giờ, phim, ghế trống; 0 ghế hiện Hết vé; cuối là số lượt xếp | Menu phụ sai báo `Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.` Lịch đã xếp chạy 1 lượt, một cặp kề nhau bị đảo chạy 2 lượt. Cùng khóa dùng mã tăng dần. Lịch rỗng chạy 0 lượt. |
| Thêm suất | Mã, tên phim, giờ HH:MM, số ghế dạng chuỗi | Thêm vào cuối lịch, báo `Đã thêm suất <mã>`; mã được bỏ khoảng trắng và viết hoa | Mã trống hoặc trùng không phân biệt hoa thường, tên trống, giờ sai định dạng hoặc ngoài 08:00–23:59, ghế không nguyên hoặc ngoài 0–200 đều báo lỗi và không thêm. |
| Đặt vé | Mã suất, số vé dạng chuỗi | Trừ số ghế, báo `Đặt vé thành công. Còn <k> ghế` | Mã không có, số vé ngoài 1–10 hoặc không nguyên, số vé vượt ghế còn lại đều báo lỗi và giữ nguyên ghế. |
| Thoát | 4 | In `Tạm biệt!` và kết thúc | Menu chính sai báo lựa chọn không hợp lệ và hiển thị lại menu. EOF hoặc ngắt bàn phím cũng kết thúc. |

Thông báo nghiệp vụ được in sau `Lỗi: `.

- Mã trống hoặc trùng báo `Mã suất trống hoặc đã có: <mã>`.
- Tên trống báo `Tên phim không được để trống`.
- Giờ sai như 07:59, 24:00, 9:15, 09:60, 09-15 hoặc chữ báo `Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59`.
- Ghế sai báo `Số ghế phải là số nguyên từ 0 đến 200`.
- Số vé sai như 0, 11 hoặc chữ báo `Số vé phải từ 1 đến 10`.
- Đặt quá ghế, kể cả suất hết vé, báo `Suất <mã> chỉ còn <k> ghế`.
- Mã không có báo `Không có suất <mã>`.

## 2. Luồng chương trình

1. Tạo lịch bằng `make_shows()` và in menu chính.
2. Đọc lựa chọn. Nếu chọn 1, đọc menu phụ, chọn chế độ `gio` hoặc `ghe`, gọi `sort_shows`, in từng suất và số lượt.
3. Nếu chọn 2, đọc bốn trường. `add_show` kiểm tra mã, tên, giờ và ghế trước khi thêm.
4. Nếu chọn 3, đọc mã và số vé. `book` tìm suất, kiểm tra số vé và ghế rồi mới cập nhật.
5. Nếu chọn 4, in lời chào và kết thúc. Lựa chọn khác in thông báo rồi quay về menu.
6. Bắt `ValueError` tại menu, in thông báo và tiếp tục. Các hàm nghiệp vụ trả dữ liệu hoặc phát sinh lỗi, không gọi `input()` hay `print()`.

## 3. So sánh hai suất

Hàm `comes_before(first, second, mode)` trả đúng khi suất thứ nhất cần đứng trước suất thứ hai.

- Chế độ giờ so sánh giờ tăng dần. Chuỗi HH:MM có hai chữ số cho mỗi phần nên thứ tự từ điển trùng thứ tự thời gian.
- Chế độ ghế so sánh số ghế giảm dần.
- Khi khóa chính bằng nhau, so sánh mã viết hoa tăng dần. Vì vậy S1 đứng trước S5 khi cùng 42 ghế.

## 4. Bubble sort có cờ

1. Sao chép list ngoài để việc đổi chỗ không đổi thứ tự lịch gốc.
2. Bắt đầu lượt với cờ `swapped = False`, tăng số lượt.
3. Duyệt từng cặp kề nhau trong đoạn chưa cố định. Nếu suất bên phải phải đứng trước, đổi chỗ và bật cờ.
4. Sau lượt, phần tử cuối đoạn đã ở đúng vị trí. Nếu cờ vẫn sai thì dừng. Nếu có đổi chỗ, tiếp tục với đoạn ngắn hơn.
5. Trả list mới và số lượt. Một lượt xác nhận có thể không có cặp để so sánh khi đoạn còn một phần tử.

```mermaid
flowchart TD
    A[Bắt đầu] --> B[Sao chép lịch và đặt số lượt bằng 0]
    B --> C{Còn đoạn cần xét?}
    C -- Không --> H[Trả lịch mới và số lượt]
    C -- Có --> D[Tăng số lượt và đặt cờ sai]
    D --> E[Duyệt các cặp kề nhau]
    E --> F[Nếu sai thứ tự thì đổi chỗ và bật cờ]
    F --> G{Có đổi chỗ?}
    G -- Không --> H
    G -- Có --> I[Thu ngắn đoạn xét]
    I --> C
```

Sao chép nông đủ vì thuật toán chỉ đổi vị trí các suất trong list ngoài. Xem lịch không thay đổi bản ghi. Đặt vé chủ động cập nhật số ghế của suất gốc.

### Chạy tay theo giờ

| Trạng thái | Thứ tự mã | Cờ sau lượt |
|---|---|---|
| Ban đầu | S1 S2 S3 S4 S5 | Chưa xét |
| Lượt 1 | S2 S3 S4 S1 S5 | Có đổi chỗ |
| Lượt 2 | S2 S4 S3 S1 S5 | Có đổi chỗ |
| Lượt 3 | S2 S4 S3 S1 S5 | Không đổi chỗ, dừng |

Lượt 2 vẫn có đổi chỗ giữa S3 và S4. Thuật toán chỉ biết không còn cặp sai khi thực hiện lượt 3. Với lịch đã đúng, lượt đầu không đổi chỗ nên dừng ngay. Với một cặp kề nhau bị đảo, lượt đầu đổi chỗ và lượt hai xác nhận.

## 5. Kiểm chứng

Chạy `python kiem_tra.py` trong thư mục bài. Kết quả thực tế là **4/4 mục đạt**.

1. Kiểm tra giờ, thêm suất, đặt vé và lỗi.
2. Kiểm tra hai chế độ, khóa phụ theo mã và lịch gốc.
3. Kiểm tra số lượt dừng sớm và lịch rỗng.
4. Chạy `main.py` bằng tiến trình con, truyền chuỗi lựa chọn có dữ liệu sai và kiểm tra thông báo theo thứ tự.
