# Phân tích và thiết kế yêu cầu đặt xe lặp

## 1. Input / Output

Đầu vào của cả ba hàm là danh sách chuỗi yêu cầu theo thứ tự thời gian. Hàm chuẩn hóa có sẵn bỏ khoảng trắng hai đầu và chuyển thành chữ hoa. Hai chuỗi chuẩn hóa bằng nhau được xem là cùng yêu cầu. Vị trí được đếm từ 1.

| Hàm | Kết quả thông thường | Các trường hợp biên |
|---|---|---|
| `first_repeat_v1` | Bộ hai số nguyên (vị trí đầu, vị trí lặp sớm nhất), hoặc `None` | Rỗng, một phần tử hoặc không lặp đều trả `None`. `["A", "B", "B", "A"]` trả `(2, 3)`. Khác kiểu chữ và khoảng trắng hai đầu vẫn được nhận diện. |
| `first_repeat_v2` | Cùng kiểu và ý nghĩa với giải pháp 1 | Cùng kết quả với giải pháp 1, kể cả khi cùng khách có điểm đến khác nhau. |
| `repeat_message` | Chuỗi thông báo có vị trí và yêu cầu chuẩn hóa | Không lặp thì ghi đúng số phần tử, kể cả 0 hoặc 1. Danh sách 200.001 phần tử có yêu cầu cuối lặp vị trí 124 trả thông báo tương ứng. |

Các hàm không thay đổi danh sách đầu vào.

## 2. Giải pháp 1

Duyệt từng yêu cầu theo thứ tự và so sánh với tất cả yêu cầu đứng trước nó, từ trái sang phải. Khi gặp chuỗi chuẩn hóa bằng nhau, trả ngay hai vị trí. Vì vị trí lặp được xét tăng dần nên kết quả là lần lặp sớm nhất.

Với ví dụ, yêu cầu thứ 4 trùng yêu cầu thứ 2, trả về (2, 4). Có 5 phép so sánh chuỗi trước khi dừng.

```text
cho mỗi vị trí j từ 1 đến n:
    hiện_tại = chuẩn_hóa(yêu_cầu[j])
    cho mỗi vị trí i từ 1 đến j - 1:
        nếu chuẩn_hóa(yêu_cầu[i]) bằng hiện_tại:
            trả (i, j)
trả None
```

## 3. Giải pháp 2

Duyệt từ đầu và lưu vị trí xuất hiện đầu tiên của mỗi chuỗi chuẩn hóa trong từ điển. Nếu khóa đã có, trả vị trí đã lưu cùng vị trí hiện tại. Nhờ duyệt theo thời gian, lần tìm thấy đầu tiên chính là lần lặp sớm nhất.

Trong ví dụ, khóa KH002>HOANKIEM ở vị trí 4 đã được lưu tại vị trí 2, nên trả (2, 4).

```text
vị_trí_đầu = từ điển rỗng
cho mỗi vị trí j từ 1 đến n:
    khóa = chuẩn_hóa(yêu_cầu[j])
    nếu khóa có trong vị_trí_đầu:
        trả (vị_trí_đầu[khóa], j)
    vị_trí_đầu[khóa] = j
trả None
```

## 4. Đo thời gian và số phép so sánh

Dữ liệu gồm các chuỗi khác nhau, nên cả hai giải pháp duyệt hết danh sách. Thời gian là giá trị nhỏ nhất trong 3 lần chạy độc lập bằng timeit, mỗi lần gọi hàm một lần. Việc tạo dữ liệu và đếm được thực hiện ngoài phần tính giờ.

| Kích thước | GP1 (giây) | GP2 (giây) | GP1 số phép so sánh | GP2 số lần kiểm tra khóa |
|---:|---:|---:|---:|---:|
| 2.000 | 0.696857 | 0.000905 | 1.999.000 | 2.000 |
| 4.000 | 2.228170 | 0.001800 | 7.998.000 | 4.000 |
| 8.000 | 6.565490 | 0.003610 | 31.996.000 | 8.000 |

GP1 đếm từng phép so sánh hai chuỗi. GP2 đếm mỗi phép kiểm tra khóa bằng toán tử in một lần, kể cả khi từ điển rỗng. Đây là số lần kiểm tra ở cấp thuật toán. Số phép so sánh khóa bên trong từ điển phụ thuộc vào hàm băm và va chạm nên không được đo bởi biến đếm này.

Máy đo và Python là Windows 11, ASUS ROG Strix G614JU, Intel64 Family 6 Model 183, 16 bộ xử lý logic, CPython 3.14.5 64-bit.

Mã đo có thể chạy từ thư mục chứa tệp Python.

```python
from timeit import repeat
from yeu_cau_lap import first_repeat_v1, first_repeat_v2, normalize

def count_v1(requests):
    comparisons = 0
    for i, request in enumerate(requests):
        current = normalize(request)
        for j in range(i):
            comparisons += 1
            if normalize(requests[j]) == current:
                return comparisons
    return comparisons

def count_v2(requests):
    positions = {}
    checks = 0
    for i, request in enumerate(requests, 1):
        current = normalize(request)
        checks += 1
        if current in positions:
            return checks
        positions[current] = i
    return checks

for n in (2000, 4000, 8000):
    data = [f"KH{i:06d}>Q1" for i in range(n)]
    t1 = min(repeat(lambda: first_repeat_v1(data), number=1, repeat=3))
    t2 = min(repeat(lambda: first_repeat_v2(data), number=1, repeat=3))
    print(n, f"{t1:.6f}", f"{t2:.6f}", count_v1(data), count_v2(data))
```

## 5. So sánh và lựa chọn

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian | O(n²) khi không lặp | Trung bình O(n), xấu nhất O(n²) nếu nhiều va chạm |
| Bộ nhớ phụ | O(1) với độ dài chuỗi bị chặn | O(n) với độ dài chuỗi bị chặn |
| Kết quả đo | Tăng gần theo bình phương kích thước | Tăng gần tuyến tính trong phép đo |
| Dễ đọc, bảo trì | Hai vòng lặp đơn giản, dễ kiểm tra | Một vòng lặp và từ điển, cần giữ vị trí đầu tiên |
| Phù hợp bối cảnh | Hữu ích để đối chiếu trên dữ liệu nhỏ | Phù hợp kiểm tra 200.000 yêu cầu mỗi phút |

Các độ phức tạp trên coi độ dài chuỗi là có giới hạn. Nếu xét độ dài tối đa L, chuẩn hóa và so sánh chuỗi có thể tốn O(L), còn bộ nhớ lưu khóa của GP2 có thể đạt O(nL).

Chọn GP2 cho repeat_message vì thời gian trung bình tăng tuyến tính và kết quả đo nhanh hơn rõ rệt. Bộ nhớ tăng theo số khóa khác nhau. Từ điển so sánh khóa đầy đủ khi cần, nên va chạm băm không làm hai chuỗi khác nhau bị coi là bằng nhau.

## 6. Chạy tay

K1 = KH001>NOIBAI, K2 = KH002>HOANKIEM, K3 = KH003>MYDINH. Cột GP1 ghi các cặp vị trí đã so sánh và tổng số phép so sánh tích lũy. Cột GP2 ghi từ điển sau khi xét và tổng số lần kiểm tra khóa.

| Vị trí | Yêu cầu chuẩn hóa | GP1 | GP2 |
|---:|---|---|---|
| 1 | K1 | Chưa so sánh, tổng 0 | {K1: 1}, tổng 1 |
| 2 | K2 | (1,2) khác, tổng 1 | {K1: 1, K2: 2}, tổng 2 |
| 3 | K3 | (1,3), (2,3) khác, tổng 3 | {K1: 1, K2: 2, K3: 3}, tổng 3 |
| 4 | K2 | (1,4) khác, (2,4) bằng, tổng 5; trả (2,4) | Tìm thấy K2 tại 2, từ điển giữ nguyên, tổng 4; trả (2,4) |
| 5 | K1 | Không xét vì đã trả kết quả | Không xét vì đã trả kết quả |

Tổng cộng GP1 thực hiện 5 phép so sánh chuỗi, GP2 thực hiện 4 lần kiểm tra khóa và 1 lần đọc vị trí đã lưu.

