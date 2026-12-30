# Phân tích bài toán đếm cặp chuyến vượt nhau

## 1. Phân tích đầu vào và đầu ra

Cho `arrivals` là danh sách chuỗi giờ đến theo định dạng `HH:MM`. Vị trí trong danh sách thể hiện thứ tự xuất bến. Với hai vị trí `i < j`, cặp chuyến vượt nhau khi `arrivals[i] > arrivals[j]`. Mỗi cặp được tính một lần.

Giả sử giờ đúng định dạng và thuộc cùng ngày. Vì giờ và phút đều có hai chữ số, Python có thể so sánh trực tiếp hai chuỗi. Đầu vào không chứa ngày nên không thể xác định thứ tự đến qua nửa đêm.

| Hàm | Đầu vào | Giá trị trả về |
|---|---|---|
| `count_overtakes_v1(arrivals)` | `list[str]` | Số nguyên không âm, đếm bằng hai vòng lặp. |
| `count_overtakes_v2(arrivals)` | `list[str]` | Cùng số nguyên với bản 1, đếm bằng chia và trộn. |
| `overtake_report(arrivals)` | `list[str]` | Chuỗi báo cáo theo kết quả của bản 2. |

Gọi n là số chuyến, k là số cặp vượt nhau. Tổng số cặp có thể tạo là `n * (n - 1) // 2`.

| Trường hợp | Hai hàm đếm | Hàm báo cáo |
|---|---:|---|
| Danh sách rỗng | 0 | `Không có chuyến` |
| Một chuyến | 0 | `Không có cặp chuyến nào vượt nhau` |
| Giờ đến không giảm, kể cả giờ trùng | 0 | `Không có cặp chuyến nào vượt nhau` |
| 13:00, 12:00, 11:00, 10:00 | 6 | `Số cặp chuyến vượt nhau: 6 trên 6 cặp` |
| Sáu chuyến trong đề | 6 | `Số cặp chuyến vượt nhau: 6 trên 15 cặp` |

Cả ba hàm đều giữ nguyên danh sách đầu vào. Hai chuyến đến cùng giờ không tạo cặp vượt nhau.

## 2. Giải pháp 1 — Duyệt từng cặp

Với mỗi chuyến i, duyệt tất cả chuyến j đứng sau nó. Nếu giờ đến của i muộn hơn giờ đến của j thì tăng biến đếm. Cách này dễ kiểm tra vì mỗi cặp được xét đúng một lần.

Trong ví dụ, chuyến 2 đến lúc 12:05 muộn hơn chuyến 3 lúc 11:55 và chuyến 6 lúc 11:50. Hai cặp này đóng góp 2 vào kết quả.

### Các bước

- B1. Đặt `count = 0`, lấy `n = len(arrivals)`.
- B2. Duyệt i từ 0 đến n−1.
- B3. Với mỗi i, duyệt j từ i+1 đến n−1. Nếu `arrivals[i] > arrivals[j]`, tăng `count` thêm 1.
- B4. Trả về `count`.

## 3. Giải pháp 2 — Chia và trộn để đếm nghịch thế

Chia danh sách theo vị trí xuất bến, đếm các cặp trong từng nửa rồi trộn hai nửa theo giờ đến tăng dần. Khi phần tử bên phải nhỏ hơn phần tử bên trái đang xét, nó tạo cặp với tất cả phần tử bên trái chưa lấy.

Ví dụ, khi trộn `[11:40, 11:55, 12:05]` và `[11:50, 12:05, 12:30]`, ta lấy 11:40 trước. Sau đó lấy 11:50 từ bên phải và cộng 2 vì bên trái còn 11:55 và 12:05.

### Các bước

- B1. Sao chép đầu vào để xử lý trên danh sách riêng.
- B2. Nếu danh sách con có không quá một phần tử, trả danh sách đó và số đếm 0.
- B3. Chia đôi theo vị trí. Gọi đệ quy cho mỗi nửa và cộng số đếm của hai nửa.
- B4. Trộn hai nửa đã xếp. Nếu phần tử trái nhỏ hơn hoặc bằng phần tử phải, lấy phần tử trái. Nếu lớn hơn, lấy phần tử phải và cộng số phần tử trái còn lại vào biến đếm.
- B5. Nối phần còn lại của hai nửa. Trả danh sách đã trộn và tổng số cặp.

Khi hai giờ bằng nhau, lấy bên trái trước để không đếm nhầm. Mỗi cặp được đếm tại lần trộn đầu tiên mà hai chuyến nằm ở hai nửa khác nhau.

## 4. Chạy tay với sáu chuyến

| Số chuyến | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|
| Giờ đến | 11:40 | 12:05 | 11:55 | 12:30 | 12:05 | 11:50 |

### Bản 1

| Chuyến i | Các chuyến j tạo cặp | Số cặp |
|---|---|---:|
| 1 | Không có | 0 |
| 2 | 3, 6 | 2 |
| 3 | 6 | 1 |
| 4 | 5, 6 | 2 |
| 5 | 6 | 1 |
| 6 | Không có | 0 |

Tổng cộng `0 + 2 + 1 + 2 + 1 + 0 = 6` cặp trên 15 cặp.

### Bản 2

Cây chia dưới đây dùng số thứ tự chuyến.

```text
[1,2,3,4,5,6]
├── [1,2,3]
│   ├── [1]
│   └── [2,3]
│       ├── [2]
│       └── [3]
└── [4,5,6]
    ├── [4]
    └── [5,6]
        ├── [5]
        └── [6]
```

Trộn từ dưới lên. Các danh sách kết quả được xếp theo giờ đến.

| Hai nửa | Kết quả trộn | Cặp mới đếm | Số cặp mới |
|---|---|---|---:|
| [2] và [3] | [3,2] | (2,3) | 1 |
| [1] và [3,2] | [1,3,2] | Không có | 0 |
| [5] và [6] | [6,5] | (5,6) | 1 |
| [4] và [6,5] | [6,5,4] | (4,6), (4,5) | 2 |
| [1,3,2] và [6,5,4] | [1,6,3,2,5,4] | (3,6), (2,6) | 2 |

Ở lần trộn cuối, chuyến 6 lúc 11:50 được lấy khi bên trái còn chuyến 3 và 2. Chuyến 2 và 5 cùng 12:05 nên không tạo cặp. Tổng cộng `1 + 0 + 1 + 2 + 2 = 6` cặp.

## 5. Số phép so sánh và kết quả đo

Chỉ đếm phép so sánh giữa hai giờ đến. Điều kiện vòng lặp và phép so sánh chỉ số không nằm trong số đếm.

**Bản 1** xét mọi cặp, nên số phép so sánh là

```text
C1(n) = n(n − 1) / 2
```

**Bản 2** phụ thuộc thứ tự giờ đến. Khi trộn hai nửa dài a và b, số phép so sánh tối đa là a+b−1. Với n ≥ 2, số phép so sánh tối đa thỏa

```text
Cmax(n) = Cmax(⌊n/2⌋) + Cmax(⌈n/2⌉) + n − 1
Cmax(0) = Cmax(1) = 0
```

Đặt h = ⌈log₂ n⌉, ta có `Cmax(n) = n*h − 2^h + 1`. Đây là cận trên. Nếu một nửa hết phần tử sớm, lần trộn đó dùng ít phép so sánh hơn.

### Cách đo

- Máy đo dùng Windows 11, Intel Core i5-13450HX, 10 lõi và 16 luồng, Python 3.15.3.
- Với mỗi n, tạo lại `random.Random(17)` và lấy ngẫu nhiên phút từ 0 đến 1439. Dữ liệu có thể chứa giờ trùng.
- Dùng biến đếm trong lớp con của `str` để ghi số lần gọi phép so sánh `>` và `<=`.
- Đo thời gian riêng bằng chuỗi thông thường. Dùng `timeit.repeat` với 3 lần lặp, mỗi lần gọi hàm một lần, lấy thời gian nhỏ nhất.

| n | So sánh bản 1 | So sánh bản 2 | Bản 1 (ms) | Bản 2 (ms) |
|---:|---:|---:|---:|---:|
| 1.000 | 499.500 | 8.719 | 43,558 | 2,511 |
| 2.000 | 1.999.000 | 19.420 | 173,899 | 5,716 |
| 4.000 | 7.998.000 | 42.850 | 772,901 | 12,534 |

Hai bản cùng trả lần lượt 245.433, 982.845 và 3.944.236 cặp. Với 20.000 chuyến, `overtake_report` mất 75,105 ms theo cùng cách đo. Thời gian thực tế thay đổi theo máy và tải hệ thống.

## 6. So sánh và lựa chọn

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian | O(n²) | O(n log n) |
| Bộ nhớ phụ | O(1) | O(n), gồm danh sách con, kết quả trộn và ngăn xếp đệ quy |
| Kết quả đo | 772,901 ms ở 4.000 chuyến | 12,534 ms ở 4.000 chuyến; báo cáo 20.000 chuyến mất 75,105 ms |
| Dễ đọc, bảo trì | Hai vòng lặp đơn giản, dễ đối chiếu | Cần theo dõi đệ quy, vị trí trộn và trường hợp bằng giờ |
| Phù hợp bối cảnh | Thuận tiện kiểm tra tuyến vài chục chuyến; số phép so sánh tăng nhanh khi n lớn | Phù hợp báo cáo tháng 20.000 chuyến và vẫn dùng được cho tuyến nhỏ |

Chọn bản 2 cho `overtake_report`. Kết quả đo 20.000 chuyến nằm dưới giới hạn 2 giây trên máy thử. Bản 2 dùng thêm bộ nhớ tuyến tính, phù hợp với quy mô dữ liệu của bài. Giữ bản 1 để đối chiếu kết quả trên danh sách nhỏ.

## 7. Mã tái lập phép đo

Chạy đoạn mã sau trong thư mục chứa `chuyen_vuot_nhau.py`.

```python
import random
import timeit

from chuyen_vuot_nhau import count_overtakes_v1, count_overtakes_v2, overtake_report


class MeasuredTime(str):
    comparisons = 0

    def __gt__(self, other):
        MeasuredTime.comparisons += 1
        return super().__gt__(other)

    def __le__(self, other):
        MeasuredTime.comparisons += 1
        return super().__le__(other)


def make_arrivals(n):
    rng = random.Random(17)
    minutes = [rng.randrange(1440) for _ in range(n)]
    return [f"{minute // 60:02d}:{minute % 60:02d}" for minute in minutes]


for size in (1000, 2000, 4000):
    arrivals = make_arrivals(size)
    measured = [MeasuredTime(value) for value in arrivals]
    results = []
    for solution in (count_overtakes_v1, count_overtakes_v2):
        MeasuredTime.comparisons = 0
        answer = solution(measured)
        comparisons = MeasuredTime.comparisons
        seconds = min(timeit.repeat(lambda: solution(arrivals), repeat=3, number=1))
        results.append((answer, comparisons, round(seconds * 1000, 3)))
    print(size, results)

arrivals = make_arrivals(20000)
seconds = min(timeit.repeat(lambda: overtake_report(arrivals), repeat=3, number=1))
print("report 20000:", round(seconds * 1000, 3), "ms")
```
