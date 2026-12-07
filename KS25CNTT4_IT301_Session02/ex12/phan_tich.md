# Phân tích và thiết kế: ước lượng thời gian chạy báo cáo

## 1. Input / Output

| Hàm | Đầu vào | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `normalize(complexity)` | Chuỗi `str` mô tả độ phức tạp | Một chuỗi chuẩn thuộc `SUPPORTED` | Trả `None` nếu không thuộc năm dạng hỗ trợ, ví dụ `O(n^3)` hoặc `O(2^n)`. |
| `estimate_steps(complexity, n)` | `complexity: str`, `n: int` | Số nguyên số bước ước lượng, tối thiểu là 1 | Trả `None` nếu không hỗ trợ hoặc `n <= 0`. Với `n = 1`, cả `O(log n)` và `O(n log n)` được nâng từ 0 lên 1. |
| `growth_ratio(complexity, n1, n2)` | `complexity: str`, `n1, n2: int` | Số thực: số bước tại `n2` chia số bước tại `n1`, làm tròn một chữ số | Trả `None` nếu một trong hai ước lượng là `None`. |
| `fits_window(complexity, n, steps_per_second, seconds)` | `str`, số nguyên `n`, tốc độ bước/giây và số giây (các số nguyên) | Chuỗi thông báo “Kịp” hoặc “Không kịp”, gồm số bước và phần vượt nếu có | Không hỗ trợ: báo tên độ phức tạp sau khi bỏ khoảng trắng đầu/cuối. `n <= 0`: trả `Số lượng dữ liệu phải lớn hơn 0.` |

## 2. Các bước chuẩn hóa

Thứ tự trong `normalize`:

1. Bỏ mọi khoảng trắng, kể cả ở giữa chuỗi (`"".join(complexity.split())`).
2. Đưa chuỗi về chữ thường để xử lý thống nhất chữ `O`/`o` và `N`/`n`.
3. Đổi ký tự mũ `²` thành `^2`.
4. Đổi chữ đầu `o` thành `O` để khớp quy ước của `SUPPORTED`.
5. Viết lại `O(logn)` thành `O(log n)` và `O(nlogn)` thành `O(n log n)`.
6. Chỉ trả chuỗi nếu nó thuộc `SUPPORTED`; dạng khác trả `None`.

| Cách viết đầu vào | Bỏ mọi khoảng trắng | Chữ thường | `²` → `^2` | `o` đầu → `O` | Dạng log về chuẩn | Kết quả |
|---|---|---|---|---|---|---|
| `" o(log N) "` | `o(logN)` | `o(logn)` | `o(logn)` | `O(logn)` | `O(log n)` | `O(log n)` |
| `"O( n log n )"` | `O(nlogn)` | `o(nlogn)` | `o(nlogn)` | `O(nlogn)` | `O(n log n)` | `O(n log n)` |
| `"O(n²)"` | `O(n²)` | `o(n²)` | `o(n^2)` | `O(n^2)` | `O(n^2)` | `O(n^2)` |

## 3. Mã giả `estimate_steps`; vì sao dùng `halvings`

```text
chuẩn = normalize(complexity)
nếu chuẩn không hỗ trợ hoặc n <= 0: trả None
nếu chuẩn là O(1): bước = 1
nếu chuẩn là O(log n): bước = halvings(n)
nếu chuẩn là O(n): bước = n
nếu chuẩn là O(n log n): bước = n * halvings(n)
nếu chuẩn là O(n^2): bước = n * n
trả max(1, bước)
```

`halvings` đã thể hiện đúng định nghĩa của bài: chia đôi số nguyên lấy phần nguyên cho đến khi còn 1 và đếm số lần. Dùng lại hàm này tránh sai khác ở các biên như `n = 1`, không cần số thực hay `math.log`, và bảo đảm kết quả nhất quán với Lesson 02.

## 4. `growth_ratio` của O(n) và O(log n)

Với `O(n)`, số bước là `n`, nên tỉ lệ chính xác là `n2 / n1` (với n dương). Ví dụ tăng từ 1.000 lên 10.000 cho tỉ lệ `10.0`.

Với `O(log n)`, số bước chỉ tăng theo số lần chia đôi. Từ 1.000 đến 10.000, số lần chia đôi tăng từ 9 lên 13, nên tỉ lệ `13 / 9` làm tròn thành `1.4`. Logarit tăng chậm hơn nhiều so với dữ liệu, nên tỉ lệ thường gần 1 khi n lớn lên theo cùng một bậc nhân.

## 5. Độ phức tạp

| Hàm | Thời gian | Lý do |
|---|---:|---|
| `halvings` | `O(log n)` | Mỗi vòng lặp chia `n` cho 2; số vòng là số lần chia đôi cho đến 1. |
| `estimate_steps` | `O(log n)` thời gian xấu nhất | Chuẩn hóa và các phép toán trên số nguyên có số bước hữu hạn; các trường hợp log gọi `halvings`, là `O(log n)`. Các trường hợp còn lại dùng một phép tính trực tiếp. |

Ước lượng `O(n^2)` không chạy một vòng lặp n² lần. Chương trình chỉ nhân `n * n` một lần để tạo con số 4.000.000.000.000. Vì vậy, trong mô hình đếm phép toán của bài (mỗi phép toán số nguyên là một bước), việc ước lượng hoàn tất tức thì; nó không thực thi báo cáo thật.
