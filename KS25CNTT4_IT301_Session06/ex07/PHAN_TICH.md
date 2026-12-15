# Phân tích và thiết kế: minigame Shopee Lắc xu

## 1. Input / Output

| Hàm / chức năng | Đầu vào | Kết quả khi hợp lệ | Trường hợp biên / lỗi |
|---|---|---|---|
| `make_turns()` (có sẵn) | Không có | List mới chứa 8 mã lượt mẫu theo thời gian | Không làm thay đổi list mẫu gốc. |
| `add_turn(turns, text)` | `turns: list[int]`, mã người dùng dạng chuỗi | Chuyển mã sang `int`, thêm một lượt vào cuối, trả mã | Chấp nhận 0, 999999 và số có số 0 đầu như `000003`; chữ, chuỗi rỗng, số âm hoặc lớn hơn 999999 báo `Mã người dùng phải là số từ 0 đến 999999`. Khi lỗi list không đổi. |
| `unique_v1(turns)` | `list[int]` theo thứ tự thời gian | List mã duy nhất theo thứ tự xuất hiện đầu tiên | List rỗng trả `[]`; không đổi list gốc; chỉ dùng list để kiểm tra trùng. |
| `unique_v2(turns)` | Cùng kiểu dữ liệu, mã trong 0..999999 | Cùng kết quả như v1, theo thứ tự lượt đầu tiên | Mã 0 và 999999 hợp lệ; list rỗng trả `[]`; không đổi list gốc; không dùng dict/set. |
| `count_turns(turns, user)` | List mã và một mã số nguyên | Số lượt có mã bằng `user` | Mã không xuất hiện trả 0. |
| `benchmark(sizes, number)` | Dãy số kích thước và số lần đo | List tuple `(n, ms_v1, ms_v2)`; thời gian trung bình mỗi lần gọi tính bằng ms | Dùng `timeit`; dữ liệu được tạo trước phần đo. |
| Chức năng 1 | Mã nhập dạng chuỗi | Ghi thêm lượt, in mã đủ 6 chữ số và tổng lượt | Mã không hợp lệ in `Lỗi: Mã người dùng phải là số từ 0 đến 999999`, rồi quay lại menu. |
| Chức năng 2 | Chọn giải pháp 1 hoặc 2 | In tổng người chơi và tối đa 10 mã đầu, mỗi mã đủ 6 chữ số | Menu phụ sai in `Lựa chọn không hợp lệ.`; list rỗng cho `0 người chơi:`. |
| Chức năng 3 | Mã cần tra | In `<mã> đã lắc <số lượt> lượt.` | Mã nhập sai in thông báo lỗi mã giống chức năng 1. |
| Chức năng 4 / 5 / menu | Lựa chọn menu | Đo hai giải pháp / thoát với `Đã khóa minigame. Tạm biệt!` | Menu chính sai in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

Các hàm nghiệp vụ chỉ nhận dữ liệu và trả kết quả; `input()` và `print()` nằm trong `main.py`. Mã hiển thị dùng `:06d` để thêm số 0 bên trái mà không đổi giá trị số nguyên.

## 2. Luồng chương trình

```text
turns = make_turns()
lặp menu:
    1: đọc mã, kiểm tra 0..999999, ghi lượt hợp lệ
    2: hỏi chọn giải pháp, gọi unique_v1 hoặc unique_v2,
       in số người chơi và tối đa 10 mã đầu
    3: đọc mã hợp lệ, đếm lượt bằng count_turns
    4: gọi benchmark trên 2.000, 4.000, 8.000 lượt và in bảng
    5: in lời chào và thoát
    lựa chọn sai: báo lỗi rồi quay lại menu
```

## 3. Hai giải pháp lọc người chơi

Lượt mẫu là:

```text
[100245, 532001, 100245, 777777, 532001, 100245, 3, 888120]
```

Kết quả theo thứ tự lượt đầu:

```text
Sau lượt 1: [100245]
Sau lượt 2: [100245, 532001]
Lượt 3: 100245 đã có, bỏ qua
Sau lượt 4: [100245, 532001, 777777]
Lượt 5 và 6: mã đã có, bỏ qua
Sau lượt 7: [100245, 532001, 777777, 3]
Sau lượt 8: [100245, 532001, 777777, 3, 888120]
```

### Giải pháp 1: dò list kết quả

Với từng lượt, kiểm tra `user_id in players`. Nếu chưa có thì thêm vào cuối. Cách này dễ hiểu và giữ đúng thứ tự đầu tiên; nhưng khi mã mới xuất hiện, phải dò toàn bộ list người chơi đã tìm thấy.

Mã giả:

```text
players = []
cho từng user_id trong turns:
    nếu user_id chưa nằm trong players:
        thêm user_id vào cuối players
trả players
```

Nếu n mã đều khác nhau, lượt thứ i phải so với i mã đã lưu. Tổng số phần tử xét là `0 + 1 + ... + (n-1) = n(n-1)/2`, xấp xỉ n²/2; trường hợp xấu nhất thời gian O(n²). Bộ nhớ cho danh sách kết quả là O(u), u là số mã duy nhất.

### Giải pháp 2: list đánh dấu theo mã

Mã người dùng bị giới hạn từ 0 đến 999999. Tạo list `seen` có 1.000.000+1 ô; chỉ số chính là mã người dùng. Khi đọc mã, xem `seen[user_id]`: nếu False thì đánh dấu True và append mã vào `players`; nếu True thì bỏ qua. Duyệt từ trái sang phải nên thứ tự người chơi đầu tiên được giữ nguyên.

Mã giả:

```text
seen = list False có MAX_ID + 1 ô
players = []
cho từng user_id trong turns:
    nếu seen[user_id] là False:
        seen[user_id] = True
        thêm user_id vào cuối players
trả players
```

Thời gian O(n + M), trong đó M=MAX_ID+1 là số ô khởi tạo; vì miền mã cố định ở một triệu giá trị, thời gian theo dữ liệu là O(n). Bộ nhớ phụ O(M) cho bảng đánh dấu cộng O(u) cho kết quả. Cách này dựa trên miền mã nhỏ, liên tục, đã biết trước; không cần dict hoặc set.

## 4. So sánh và số đo

Đo bằng `timeit`, `number=3`, lấy thời gian trung bình một lần gọi. Dữ liệu giả lập được tạo trước phần đo. Kết quả phụ thuộc phiên bản Python và tải máy.

| Tiêu chí | Giải pháp 1: dò kết quả | Giải pháp 2: list đánh dấu |
|---|---|---|
| Tốc độ | Xấu nhất O(n²); dữ liệu đo tăng gần 4 lần khi n gấp đôi | O(n+M); dữ liệu đo nhanh và ổn định hơn, 300.000 lượt dưới 1 giây |
| Bộ nhớ phụ | O(u), chỉ chứa mã duy nhất; phụ thuộc số người chơi | O(M) cho seen và O(u) kết quả; khoảng 8 MB cho bảng đánh dấu trên máy đo |
| Độ dễ đọc | Rất trực quan: kiểm tra mã đã có trong kết quả chưa | Cần hiểu chỉ số mã và bảng boolean |
| Dễ bảo trì | Ngắn, miền mã thay đổi không cần đổi cấu trúc | Dễ dự đoán hiệu năng; nếu giới hạn mã đổi phải điều chỉnh kích thước bảng |
| Phù hợp bối cảnh | Tốt cho dữ liệu nhỏ, không phù hợp hàng trăm nghìn lượt | Phù hợp đợt 12.12 vì mã có miền giới hạn và cần tốc độ cao |

Số đo trên máy này:

| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) | Tỷ lệ khi n gấp đôi (v1 / v2) |
|---:|---:|---:|---:|
| 2.000 | 15,77 | 5,49 | — |
| 4.000 | 59,51 | 6,47 | 3,77x / 1,18x |
| 8.000 | 230,01 | 6,29 | 3,87x / 0,97x |

Máy đo: Python 3.14.5, Windows 11 (10.0.26300), `Intel64 Family 6 Model 183 Stepping 1, GenuineIntel` theo `platform.processor()`. Bảng đánh dấu chiếm `sys.getsizeof(seen) = 8.000.056` byte; list kết quả 150.001 người chơi trong dữ liệu giả lập chiếm `1.283.160` byte. Tổng dung lượng hai list khoảng 9.283.216 byte (xấp xỉ 8,85 MiB), chưa tính list lượt đầu vào; `sys.getsizeof` đo phần chứa trực tiếp của list, không cộng đệ quy kích thước đối tượng phần tử.

Chọn giải pháp 2 cho chức năng danh sách người chơi vì miền mã 0..999999 cố định cho phép tra cứu trực tiếp bằng chỉ số. Dù dùng thêm khoảng 8 MB cho bảng đánh dấu, nó xử lý 300.000 lượt dưới giới hạn 1 giây; giải pháp 1 cần hàng trăm nghìn triệu lượt so sánh khi số mã duy nhất lớn.
