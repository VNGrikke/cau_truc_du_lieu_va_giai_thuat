# Phân tích và thiết kế: sao kê MB Bank

## 1. Input / Output

| Hàm / chức năng | Đầu vào | Kết quả bình thường | Bẫy / lỗi |
|---|---|---|---|
| `make_txs()` (có sẵn) | Không có | List mới gồm các giao dịch mẫu, theo thứ tự cũ đến mới | Tạo bản sao các bản ghi để có thể thêm giao dịch mà không sửa dữ liệu mẫu. |
| `money(amount)` (có sẵn) | Số nguyên `int` | Chuỗi có dấu, dấu phân cách nghìn và hậu tố `đ` | Số dương có `+`, số âm có `-`. |
| `add_tx(txs, content, amount_text)` | `list[list]`, nội dung `str`, số tiền nhập dưới dạng `str` | Thêm bản ghi `[mã, nội dung đã trim, số tiền int]` vào cuối và trả bản ghi; mã tiếp theo như `MB006` | Nội dung trống báo `Nội dung không được để trống`; `0`, `-0`, số thập phân, chữ, chuỗi rỗng hoặc chỉ dấu báo `Số tiền phải là số nguyên khác 0 (âm là tiền ra)`. Khi lỗi, lịch sử không đổi. Dấu `+` được chấp nhận. |
| `latest_first(txs, k)` | `txs: list[list]` cũ trước mới sau, `k: int` | List mới có tối đa k giao dịch, mới nhất trước; mỗi giao dịch có dạng `[mã, nội dung, số tiền]` | `k > len(txs)` trả tất cả theo thứ tự mới nhất trước; k=0 hoặc âm trả `[]`; lịch sử rỗng trả `[]`; không sửa list gốc. |
| `capacity_steps(n)` | `n: int` số phần tử cần thêm | List tuple `(số phần tử, sys.getsizeof(list))`, gồm mốc 0 và mỗi lúc dung lượng đổi | Các mốc phụ thuộc phiên bản Python và máy; không cố định theo ví dụ Python 3.10. |
| `benchmark(sizes, number)` | Dãy kích thước `int`, số lần đo `number` | List tuple `(n, ms_cũ, ms_mới)`; thời gian là trung bình một lần gọi tính bằng mili giây | Bản cũ tăng rất nhanh khi n tăng; bản mới đọc từ cuối và append. |
| CLI 1: sao kê | Số giao dịch k | In các giao dịch mới nhất trước theo mẫu `<mã> | <nội dung> | <tiền>` | k lớn in toàn bộ; lịch sử rỗng hoặc k=0 không in dòng giao dịch; k không nguyên/âm báo `Lỗi: Số giao dịch phải là số nguyên không âm`. |
| CLI 2: ghi giao dịch | Nội dung, số tiền có dấu | Thêm vào lịch sử và in `Đã ghi <mã>: <tiền>.` | Lỗi nội dung/số tiền in `Lỗi: <thông báo>` rồi quay lại menu. |
| CLI 3: dung lượng | n từ 1 đến 100 | In header và các mốc dung lượng thật | Sai n báo `Lỗi: Số phần tử phải là số nguyên từ 1 đến 100`. |
| CLI 4–5 / menu | Lựa chọn dạng chuỗi | In benchmark hoặc thoát với `Cảm ơn quý khách đã sử dụng MB Bank!` | Lựa chọn ngoài 1–5 báo `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi hiện lại menu. |

Các hàm nghiệp vụ chỉ nhận dữ liệu và trả kết quả; `input()`/`print()` nằm trong `main.py`. `latest_first` tạo list kết quả mới nhưng giữ nguyên các bản ghi trong lịch sử. `add_tx` chỉ thêm khi cả nội dung lẫn số tiền đã hợp lệ.

## 2. Luồng chương trình

```text
txs = make_txs()
lặp menu:
    1: đọc k; kiểm tra k không âm; gọi latest_first; in từng giao dịch với money()
    2: đọc nội dung và số tiền; gọi add_tx; in mã và tiền hoặc báo lỗi
    3: đọc n trong 1..100; in header và capacity_steps(n)
    4: gọi benchmark(SIZES); in thời gian bản cũ/mới
    5: in lời cảm ơn và kết thúc
    lựa chọn khác: báo lỗi và quay lại menu
```

## 3. `insert(0)` so với đọc từ cuối

`statement_slow` duyệt lịch sử từ cũ đến mới rồi chèn từng giao dịch ở chỉ số 0. Với n giao dịch, lần chèn thứ i phải dời i tham chiếu đã có; tổng số tham chiếu dịch là `0 + 1 + ... + (n-1) = n(n-1)/2`, nên thời gian `O(n²)`.

`latest_first` đi chỉ số từ cuối về đầu và `append` vào list kết quả. Với k giao dịch hiển thị, thời gian `O(k)` và bộ nhớ `O(k)` cho list kết quả. Nếu lấy toàn bộ n thì là `O(n)`.

### Đo timeit trên máy này

Đo bằng `timeit.timeit`, `number=3`; bảng ghi trung bình thời gian một lần gọi. Các list đầu vào được tạo trước khi chạy benchmark. Đây là thời gian đo trên máy cụ thể; tải hệ thống có thể làm kết quả dao động.

| n | `insert(0)` (ms) | Đọc từ cuối (ms) | Tỷ lệ khi n gấp đôi, bản cũ | Tỷ lệ khi n gấp đôi, bản mới |
|---:|---:|---:|---:|---:|
| 20.000 | 112,20 | 1,37 | — | — |
| 40.000 | 420,63 | 3,46 | 3,75x | 2,52x |
| 80.000 | 2.285,65 | 6,26 | 5,43x | 1,81x |

Phiên bản/máy: Python 3.14.5, Windows 11 (10.0.26300), `Intel64 Family 6 Model 183 Stepping 1, GenuineIntel` theo `platform.processor()`. Lý thuyết dự đoán bản cũ tăng khoảng 4 lần và bản mới khoảng 2 lần khi n gấp đôi. Các tỷ lệ đo thực tế lệch do nhiễu đo, nhưng cho thấy rõ bản cũ tăng nhanh hơn và bản mới phù hợp với sao kê dài.

## 4. Mốc dung lượng list (n = 40)

Đo trên cùng máy bằng `sys.getsizeof`, bao gồm phần header của list:

| Số phần tử | `getsizeof` (byte) | Tăng thêm từ mốc trước (byte) |
|---:|---:|---:|
| 0 | 56 | — |
| 1 | 88 | 32 |
| 5 | 120 | 32 |
| 9 | 184 | 64 |
| 17 | 248 | 64 |
| 25 | 312 | 64 |
| 33 | 376 | 64 |

`capacity_steps(40)` đọc số đo thực từ máy đang chạy; không mã hóa cứng các mốc trên vì Python khác có thể cấp phát khác.

`append` thường dùng một ô còn trống trong vùng dung lượng hiện tại nên thao tác thường có chi phí O(1). Thỉnh thoảng vùng cũ đầy, Python cấp phát vùng lớn hơn và chép các tham chiếu sang đó; lần thêm riêng lẻ này tốn O(n). Vì dung lượng được tăng theo nấc, số lần chép không xảy ra ở mọi lần thêm, nên chi phí trung bình trên mỗi `append` là O(1) (amortized), dù có một số lần tăng dung lượng đắt hơn.
