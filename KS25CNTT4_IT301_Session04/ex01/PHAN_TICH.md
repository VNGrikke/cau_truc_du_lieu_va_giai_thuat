# Phân tích và thiết kế: Highlands Membership CLI

## 1. Input / Output

| Thành phần | Đầu vào | Kết quả / xử lý thường | Trường hợp đặc biệt |
|---|---|---|---|
| `total_points(bills)` | `list[int]` số tiền hóa đơn, theo thứ tự cũ đến mới | `int`: tổng của `bill // 10000` cho từng hóa đơn | List rỗng trả `0`; hóa đơn dưới 10.000đ góp `0`, đúng 10.000đ góp `1`. Không sửa list. |
| `count_big(bills, threshold)` | `list[int]`, `threshold: int` | `int`: số hóa đơn `>= threshold` | List rỗng trả `0`; bằng ngưỡng được đếm. Không sửa list. |
| `largest(bills)` | `list[int]` | Hóa đơn lớn nhất dạng `int` | List rỗng trả `None`; một hóa đơn trả chính hóa đơn đó. Không sửa list. |
| `tier(points)` | `points: int` | Tên hạng `str`: Thành viên (<50), Bạc (50–99), Vàng (100–199), Kim cương (>=200) | Ngưỡng đúng 50/100/200 thuộc hạng mới. |
| Xem lịch sử | Chọn `1`; lịch sử hiện có | In mỗi hóa đơn theo thứ tự, số thứ tự bắt đầu từ 1, sau đó in tổng điểm và hạng | List rỗng in `Chưa có hóa đơn nào.` |
| Thêm hóa đơn | Chọn `2`, chuỗi nhập tiền | Với số nguyên 1.000–5.000.000: thêm cuối list và in tiền/điểm mới | Số không nguyên hoặc ngoài khoảng in chính xác `Lỗi: Số tiền phải là số nguyên từ 1.000 đến 5.000.000`; lịch sử không đổi. |
| Đếm hóa đơn lớn | Chọn `3`, ngưỡng nhập vào | Với số nguyên dương in số hóa đơn `>=` ngưỡng | Không phải số nguyên dương in `Lỗi: Ngưỡng phải là số nguyên dương`; lịch sử không đổi. |
| Hóa đơn lớn nhất | Chọn `4` | In hóa đơn lớn nhất | Lịch sử rỗng in `Chưa có hóa đơn nào.` |
| Thoát / menu sai | Chọn `5` / mọi lựa chọn khác | Thoát với `Cảm ơn quý khách. Hẹn gặp lại!` / báo `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi hiện lại menu. | Nhập sai ở một chức năng không làm chương trình dừng. |

Các thông báo tiền dùng dấu chấm phân cách hàng nghìn và hậu tố `đ`. Hàm nghiệp vụ trong `tich_diem.py` chỉ nhận dữ liệu và trả kết quả; `input()` và `print()` nằm trong `main.py`.

## 2. Luồng chương trình

```text
Khởi tạo bills từ SAMPLE_BILLS
lặp:
    in menu, đọc lựa chọn
    nếu 1: nếu rỗng báo chưa có; nếu không in từng hóa đơn, tổng điểm, hạng
    nếu 2: đọc số nguyên, kiểm tra khoảng; hợp lệ thì thêm cuối list và báo điểm mới
    nếu 3: đọc số nguyên dương; hợp lệ thì đếm hóa đơn >= ngưỡng
    nếu 4: gọi largest; in hóa đơn lớn nhất hoặc thông báo lịch sử rỗng
    nếu 5: in lời cảm ơn và kết thúc
    còn lại: in thông báo lựa chọn sai rồi lặp lại
```

## 3. Thiết kế đệ quy

Ba hàm tính toán nhận list và mỗi lần xử lý phần tử đầu cùng list phần còn lại. Chúng không gán vào list hay thay đổi hóa đơn.

### `total_points`

- **Cơ sở:** list rỗng trả `0`.
- **Bước đệ quy:** điểm hóa đơn đầu (`bills[0] // 10000`) cộng kết quả `total_points(bills[1:])`.
- **Dừng:** độ dài giảm một ở mỗi lần gọi; sau hữu hạn bước list rỗng.

Chuỗi lời gọi cho `[45000, 120000, 59000]`:

```text
total_points([45000, 120000, 59000])
= 4 + total_points([120000, 59000])
= 4 + 12 + total_points([59000])
= 4 + 12 + 5 + total_points([])
= 4 + 12 + 5 + 0
= 21 điểm
```

### `count_big`

- **Cơ sở:** list rỗng trả `0`.
- **Bước đệ quy:** cộng `1` nếu phần tử đầu `>= threshold`, nếu không cộng `0`, rồi gọi với `bills[1:]`.
- **Dừng:** mỗi lần bỏ một phần tử, nên độ dài tiến tới 0.

### `largest`

- **Cơ sở:** list rỗng trả `None`; list một phần tử trả phần tử đó.
- **Bước đệ quy:** tìm lớn nhất trong phần còn lại, rồi so với phần tử đầu và trả số lớn hơn.
- **Dừng:** độ dài giảm một đến list một phần tử (hoặc rỗng).

## 4. Lịch sử 5.000 hóa đơn

Với Python mặc định, đệ quy sâu khoảng 5.000 tầng vượt giới hạn ngăn xếp đệ quy (thường xấp xỉ 1.000), nên các hàm này có thể ném `RecursionError`. Ngoài ra, cắt `bills[1:]` ở mỗi tầng sao chép nhiều phần tử nên tốn thời gian và bộ nhớ bậc hai. Để xử lý lịch sử dài, nên chuyển sang vòng lặp hoặc đệ quy trên chỉ số (không tạo lát cắt); nhưng yêu cầu bài tập bắt buộc tách đầu/phần còn lại bằng đệ quy nên bản thực hành giữ đúng ràng buộc đó và nêu rõ giới hạn.

## 5. Kiểm tra

`kiem_tra.py` chia yêu cầu thành bảy nhóm: tổng điểm/hạng và trường hợp cơ sở; đếm ngưỡng; hóa đơn lớn nhất; không sửa lịch sử; kiểm tra tiền sai; kiểm tra ngưỡng/menu sai; và luồng CLI mẫu từ đầu tới thoát. Kỳ vọng được tính trực tiếp theo quy tắc trước khi chạy.

| Dữ liệu | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| `[45000, 120000, 59000]` | 21 điểm; hạng Thành viên | 21 điểm; Thành viên |
| `[]` | tổng 0, đếm 0, lớn nhất `None` | tổng 0, đếm 0, lớn nhất `None` |
| `[9999, 10000]` | tổng điểm 1 | 1 |
| `[10000, 20000, 30000]`, ngưỡng 20000 | đếm 2; lớn nhất 30000 | đếm 2; lớn nhất 30000 |
| Mẫu 6 hóa đơn | 51 điểm, Bạc; từ 60.000đ có 4; lớn nhất 210.000đ | 51 điểm, Bạc; 4; 210.000đ |
| Thêm `abc`, ngưỡng `0`, chọn menu `9` | Ba thông báo lỗi đúng nguyên văn; chương trình vẫn chạy | Được kiểm tra qua `kiem_tra.py` |
