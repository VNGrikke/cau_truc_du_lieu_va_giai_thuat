# Phân tích và thiết kế: tiết kiệm tích lũy Techcombank

## 1. Input / Output

| Chức năng / hàm | Đầu vào | Kết quả bình thường | Trường hợp đặc biệt / lỗi |
|---|---|---|---|
| `parse_money` (có sẵn) | Chuỗi tiền gửi | Số nguyên từ 1.000.000 đến 10.000.000.000 đồng | Dữ liệu sai báo `Số tiền phải là số nguyên từ 1.000.000 đến 10.000.000.000`; CLI thêm tiền tố `Lỗi: `. |
| `parse_rate` (có sẵn) | Chuỗi phần trăm, dùng dấu phẩy hoặc chấm, tối đa 2 chữ số thập phân | Số nguyên điểm cơ bản; ví dụ `6,5` → `650` | Ngoài 0–20% hoặc sai dạng báo `Lãi suất phải từ 0 đến 20 (%/năm), tối đa 2 chữ số thập phân`; CLI thêm `Lỗi: `. |
| `balance_after(principal, rate_bp, months)` | Số dư `int`, lãi suất `int` điểm cơ bản/năm, số tháng `int` | Số dư nguyên sau khi nhập lãi vào gốc mỗi tháng | 0 tháng trả lại gốc. Lãi suất 0 hoặc tiền lãi làm tròn thành 0 khiến số dư giữ nguyên. CLI chỉ nhận 1–600 tháng. |
| `months_to_reach(principal, rate_bp, target, months=0)` | Số dư, lãi suất điểm cơ bản, mục tiêu và bộ đếm tháng đều là số nguyên | Số tháng nhỏ nhất để số dư đạt/vượt mục tiêu | Mục tiêu <= gốc trả 0. Nếu lãi tháng bằng 0 báo `Số dư không tăng, không bao giờ đạt mục tiêu`; nếu quá 600 tháng báo `Cần hơn 600 tháng để đạt mục tiêu`. |
| `yearly_table(principal, rate_bp, years)` | Gốc `int`, lãi suất điểm cơ bản `int`, số năm `int` | List số dư cuối từng năm, từ năm 1 trở đi | 0 năm trả `[]`; CLI chỉ nhận 1–50 năm. |
| Chức năng 1 | Tiền gửi và lãi suất dạng chuỗi | Lưu cả hai giá trị sau khi cả hai hợp lệ; in số tiền và lãi suất 2 chữ số thập phân | Sai một trong hai giá trị in lỗi tương ứng và không lưu dữ liệu dở dang. |
| Chức năng 2 | Số tháng 1–600 | In `Sau <n> tháng: <tiền>.` | Sai số tháng in `Lỗi: Số tháng phải là số nguyên từ 1 đến 600`; chưa nhập gốc/lãi in `Chưa nhập tiền gửi và lãi suất (chức năng 1).` |
| Chức năng 3 | Mục tiêu theo quy tắc `parse_money` | In `Cần <k> tháng để đạt <tiền>.` | Gốc đã đạt mục tiêu trả 0 tháng; lãi bằng 0 hoặc cần quá 600 tháng in đúng lỗi đã nêu. |
| Chức năng 4 | Số năm 1–50 | In mỗi dòng `Năm <i>: <tiền>` | Sai số năm in `Lỗi: Số năm phải là số nguyên từ 1 đến 50`; chưa nhập dữ liệu thì báo cần chức năng 1. |
| Chức năng 5 / menu | Lựa chọn menu dạng chuỗi | Thoát với `Cảm ơn quý khách đã sử dụng dịch vụ Techcombank!` | Lựa chọn khác 1–5 in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi hiện menu lại. |

Các phép tính tiền lãi đều dùng số nguyên: `interest = balance * rate_bp // 120000`, sau đó cộng lãi vào số dư. Hàm nghiệp vụ không đọc bàn phím hay in màn hình; giao diện và thông báo thuộc `main.py`.

## 2. Luồng chương trình

```text
Khởi tạo principal và rate_bp là chưa có giá trị
lặp menu:
    đọc lựa chọn
    nếu 1: đọc và kiểm tra tiền gửi, lãi suất; chỉ lưu khi cả hai hợp lệ
    nếu 2, 3 hoặc 4 mà chưa có dữ liệu: báo yêu cầu chạy chức năng 1
    nếu 2: đọc số tháng 1..600, gọi balance_after, in số dư
    nếu 3: đọc mục tiêu, gọi months_to_reach, in số tháng cần thiết
    nếu 4: đọc số năm 1..50, gọi yearly_table, in từng số dư cuối năm
    nếu 5: in lời cảm ơn và kết thúc
    nếu lựa chọn sai hoặc dữ liệu sai: in thông báo và quay lại menu
```

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| `balance_after` | `months <= 0`: trả số dư hiện tại | Tính lãi tháng hiện tại, cộng vào gốc, gọi lại với `months - 1` | Số tháng giảm đúng 1 mỗi lần; sau hữu hạn lần về 0. |
| `months_to_reach` | Nếu `principal >= target`, trả số tháng đã trôi qua | Tính lãi tháng; nếu lãi 0 thì báo lỗi ngay, nếu không gọi lại với số dư mới và `months + 1` | Mỗi bước hoặc tăng số dư và bộ đếm tháng, hoặc dừng ngay nếu không tăng; giới hạn 600 tháng chặn trường hợp quá dài. |
| `yearly_table` | `years <= 0`: trả list rỗng | Tính số dư sau 12 tháng, ghép vào đầu kết quả của lời gọi với số dư mới và `years - 1` | Số năm giảm 1 mỗi lần đến 0. |

### Ví dụ công thức lãi nhập gốc

Với gốc 100.000.000đ, lãi suất 650 điểm cơ bản (6,50%/năm), tiền lãi tháng đầu là:

```text
100.000.000 * 650 // 120.000 = 541.666đ
Số dư mới = 100.541.666đ
```

Tháng kế tiếp lấy 100.541.666đ làm gốc mới. `balance_after` lặp bước này bằng đệ quy, không nhân lãi suất năm một lần rồi chia.

## 4. Độ sâu đệ quy và giới hạn 600 tháng

`months_to_reach` chỉ tăng `months` khi số dư tăng. Khi số dư không tăng, nó ném `ValueError` trước khi gọi tiếp, nên lãi suất 0% hoặc khoản lãi bị làm tròn xuống 0 không thể tạo đệ quy vô hạn. Nếu mục tiêu chưa đạt sau 600 tháng, lời gọi tại `months == 600` ném lỗi `Cần hơn 600 tháng để đạt mục tiêu`.

Do đó tối đa có 601 tầng/lời gọi của `months_to_reach`: lời gọi ban đầu ở tháng 0, tối đa 600 bước tiến, rồi lời gọi kiểm tra tháng 600 sẽ trả kết quả nếu vừa đạt mục tiêu hoặc báo quá giới hạn. 601 thấp hơn nhiều giới hạn đệ quy mặc định thường khoảng 1.000 tầng của Python, vì vậy trường hợp quá dài được báo bằng thông báo nghiệp vụ thay vì `RecursionError`. `balance_after` được giới hạn 600 tháng ở giao diện; `yearly_table` tối đa 50 mức, mỗi mức gọi phép tính 12 tháng.

## 5. Kết quả kiểm tra

Chạy `python kiem_tra.py`: cả 6 mục đạt. Bộ kiểm tra xác nhận số dư sau 0/1/12 tháng, kết quả 12 tháng là 106.697.178đ, tìm 34 tháng để đạt 120.000.000đ, dừng khi lãi tháng bằng 0, báo quá 600 tháng đúng lỗi, bảng cuối năm và luồng CLI có dữ liệu sai.
