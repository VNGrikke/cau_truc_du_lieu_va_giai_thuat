# Phân tích và thiết kế: định dạng tiền

## 1. Input / Output

| Hàm | Đầu vào | Kết quả trả về |
|---|---|---|
| `format_money(amount)` | `amount: int`, số tiền nguyên, có thể âm | `str`, các nhóm ba chữ số ngăn cách bằng dấu chấm. 0, số dưới 1.000 và số âm nhỏ được giữ đúng chữ số; ví dụ `0` → `"0"`, `950` → `"950"`, `-999` → `"-999"`. Nhóm sau nhóm đầu được đệm đủ ba chữ số: `1005` → `"1.005"`, `1000005` → `"1.000.005"`. Số âm có dấu đầu chuỗi: `-1500000` → `"-1.500.000"`. Số lớn tùy ý như `2500000000` → `"2.500.000.000"`. |
| `receipt_line(name, amount)` | `name: str`, `amount: int` | `str` theo mẫu `Chuyển tiền cho <tên>: <số tiền>đ`. Khoảng trắng đầu/cuối bị bỏ, nhiều khoảng trắng giữa từ gộp thành một. Tên rỗng sau chuẩn hóa thành `Không rõ người nhận`. Ví dụ `("  Nguyễn   Văn An ", 1005000)` → `"Chuyển tiền cho Nguyễn Văn An: 1.005.000đ"`; tên chỉ có dấu cách và `20000` → `"Chuyển tiền cho Không rõ người nhận: 20.000đ"`. |

## 2. Thiết kế đệ quy của `format_money`

- **Trường hợp cơ sở:** `0 <= amount < 1000`, trả về `str(amount)`; không còn nhóm nghìn nào cần xử lý.
- **Ghép kết quả:** định dạng đệ quy `amount // 1000`, sau đó nối `.` và `amount % 1000` được đệm trái bằng số 0 đến đủ ba chữ số.
- **Tiến về cơ sở:** mỗi lời gọi đệ quy chia `amount` nguyên cho 1000, làm số chữ số giảm ba; cuối cùng phần đầu nhỏ hơn 1.000.

### Chạy tay `format_money(1005000)`

| Lời gọi | Phần đầu `// 1000` | Ba chữ số cuối `% 1000` | Kết quả khi quay lên |
|---:|---:|---:|---|
| `1005000` | `1005` | `0` → `000` | `1.005.000` |
| `1005` | `1` | `5` → `005` | `1.005` |
| `1` | — | — | `1` (cơ sở) |

Khi quay lên từ `1`, lời gọi `1005` ghép `1.005`; lời gọi `1005000` ghép `1.005.000`. Cách viết nhanh gây `1.5.0` nếu ghép phần đầu đã định dạng, dấu chấm và giá trị `% 1000` ở dạng số thập phân: `1005` tạo `1.5`, rồi `1005000` nối thành `1.5.0`. Cần đệm mỗi nhóm cuối về độ rộng ba.

### Số âm và số lần gọi

Dấu âm được xử lý trước khi đệ quy: đổi sang trị tuyệt đối, định dạng như số không âm rồi thêm `-` ở đầu. Cách này giữ dấu ngoài các dấu phân nhóm và không làm sai trường hợp cơ sở. Với số d chữ số dương, số lời gọi đệ quy đến cơ sở là `ceil(d / 3)` (tính cả lời gọi đầu; dương nhỏ hơn 1.000 có một lời gọi). Độ sâu tăng khoảng một lời gọi trên mỗi ba chữ số. Với số nguyên có độ dài thông thường, không đáng lo `RecursionError`; một số nguyên có hàng nghìn chữ số có thể chạm giới hạn đệ quy của Python.

## 3. Cách duyệt chuỗi thay thế

Cách đổi `str(amount)` rồi chèn dấu chấm từ phải sang có thể làm bằng vòng lặp, nên không cần đệ quy. Ưu điểm: thao tác trực tiếp theo từng ký tự và dễ kiểm soát nhóm. Nhược điểm: phải tự xử lý dấu âm và vị trí chèn, đồng thời dùng vòng lặp/chuỗi trung gian; cách chia cho 1000 diễn đạt trực tiếp ý tưởng đệ quy của bài học.

## 4. Bộ dữ liệu thử

Kết quả mong đợi được tính theo quy tắc nhóm ba chữ số trước khi chạy. Kết quả chạy thật ghi nhận khi chạy `python dinh_dang_tien.py`.

| Đầu vào | Bẫy được phủ | Mong đợi | Chạy thật |
|---|---|---|---|
| `0`, `7`, `950` | Dưới 1.000 | `0`, `7`, `950` | `0`, `7`, `950` |
| `1005` | Nhóm cuối có số 0 đầu | `1.005` | `1.005` |
| `1000005` | Nhóm giữa bằng 000 | `1.000.005` | `1.000.005` |
| `-1500000`, `-999` | Số âm | `-1.500.000`, `-999` | `-1.500.000`, `-999` |
| `2500000000` | Số rất lớn | `2.500.000.000` | `2.500.000.000` |
| `("  Nguyễn   Văn An ", 1005000)` | Tên thừa khoảng trắng | `Chuyển tiền cho Nguyễn Văn An: 1.005.000đ` | `Chuyển tiền cho Nguyễn Văn An: 1.005.000đ` |
| `("   ", 20000)` | Tên trống | `Chuyển tiền cho Không rõ người nhận: 20.000đ` | `Chuyển tiền cho Không rõ người nhận: 20.000đ` |

## 5. Độ phức tạp

Gọi d là số chữ số của `abs(amount)`. Mỗi mức xử lý một nhóm ba chữ số nên có `O(d)` thời gian và `O(d)` bộ nhớ ngăn xếp/kết quả. Nếu biểu diễn theo giá trị `n = abs(amount)`, số mức là `O(log n)` vì mỗi lần chia cho 1000; hai cách ghi tương đương vì số chữ số `d` của n là `Theta(log n)` (với n > 0). Trường hợp n = 0 là hằng số `O(1)`.
