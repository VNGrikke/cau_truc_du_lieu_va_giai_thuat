# Phân tích và thiết kế: xoay vòng lượt ưu tiên

## 1. Input / Output

| Hàm | Đầu vào | Trả về bình thường | Trường hợp biên |
|---|---|---|---|
| `rotate_v1(drivers, k)` | `drivers: list[str]`, `k: int` | List mới sau khi xoay trái `k % n` bước; k âm được hiểu là xoay phải | List rỗng trả `[]`; k=0 hoặc bội số n trả bản sao cùng thứ tự; không sửa list gốc. |
| `rotate_v2(drivers, k)` | Cùng kiểu dữ liệu | Cùng kết quả với v1, bằng cắt hai đoạn và nối | Hàng rỗng trả `[]`; một người luôn giữ nguyên thứ tự; không sửa list gốc. |
| `next_round_message(drivers, k)` | Cùng list và số lượt | Chuỗi gồm tài xế ưu tiên đầu tiên sau xoay và tối đa hai người kế tiếp | Hàng rỗng trả `Chưa có tài xế nào trong hàng.`; một người có phần sau để trống: `..., tiếp theo: `. |

Với n người không rỗng, chuẩn hóa số bước bằng `shift = k % n`, cho kết quả trong `[0, n-1]`. Nhờ phép modulo của Python, k âm tự trở thành phép xoay phải tương đương.

## 2. Giải pháp 1: pop đầu rồi append cuối

Ý tưởng: tạo bản sao của hàng, chuẩn hóa bước xoay, rồi lặp `shift` lần. Mỗi vòng lấy người đầu bằng `pop(0)` và đưa xuống cuối bằng `append`; đây là cách mô phỏng trực tiếp thao tác thủ công nhưng mỗi lần pop phải dịch các tham chiếu còn lại.

Minh họa với `[An, Bình, Chi, Dũng, Em]`, k=7: `7 % 5 = 2`, nên thực hiện hai lượt hiệu dụng. Lượt 1: `[Bình, Chi, Dũng, Em, An]`; lượt 2: `[Chi, Dũng, Em, An, Bình]`.

Mã giả:

```text
nếu hàng rỗng: trả list rỗng
shift = k % n
result = bản sao của drivers
lặp shift lần:
    người_đầu = result.pop(0)
    result.append(người_đầu)
trả result
```

Với n=5, k=7, hai lần pop dịch 4 rồi 3 tham chiếu, tổng 7 tham chiếu dịch trong list bản sao. Phép tạo bản sao ban đầu còn sao chép 5 tham chiếu.

## 3. Giải pháp 2: cắt hai đoạn rồi ghép

Ý tưởng: chuẩn hóa shift một lần, lấy đoạn từ vị trí shift đến cuối, rồi nối đoạn đầu trước shift vào sau. Không có thao tác xoay từng lượt; mỗi phần tử được sao chép số lần hằng định khi tạo hai lát cắt và list kết quả.

Minh họa với cùng hàng và k=7: shift=2. `drivers[2:]` là `[Chi, Dũng, Em]`, `drivers[:2]` là `[An, Bình]`; ghép thành `[Chi, Dũng, Em, An, Bình]`.

Mã giả:

```text
nếu hàng rỗng: trả list rỗng
shift = k % n
trả drivers[shift:] + drivers[:shift]
```

Với n=5, hai lát cắt sao chép tổng cộng 5 tham chiếu; phép nối sao chép thêm 5 tham chiếu vào list kết quả, tổng cộng 10 lượt sao chép tham chiếu. `drivers` gốc không bị sửa.

## 4. Đo thời gian và số tham chiếu

Đo bằng `timeit.repeat` với một lần gọi mỗi lượt lặp, lấy trung vị của 3 lần cho v1 và 7 lần cho v2. List đầu vào được tạo trong phần `setup` nên thời gian chỉ đo hàm xoay. `k=n-1`. Mã đếm dịch tham chiếu v1 dùng `shifted_refs += len(result) - 1` trước mỗi `pop(0)`; với v2, biến `copied_refs` cộng độ dài hai lát cắt rồi cộng n cho phép nối. Các biến đếm được chạy riêng, không làm nhiễu thời gian đo.

| n | k | v1 (giây, trung vị) | v2 (giây, trung vị) | Ref bị dịch v1 | Ref được sao chép v2 |
|---:|---:|---:|---:|---:|---:|
| 10.000 | 9.999 | 1,693220 | 0,000127 | 49.995.000 | 20.000 |
| 20.000 | 19.999 | 4,312559 | 0,000453 | 199.990.000 | 40.000 |
| 40.000 | 39.999 | 3,972514 | 0,000324 | 799.980.000 | 80.000 |

Môi trường đo: Python 3.14.5; Windows 11 (10.0.26300); nền tảng `Intel64 Family 6 Model 183 Stepping 1, GenuineIntel` theo `platform.processor()`. Số đo nhỏ có thể dao động theo tải hệ thống; phép đếm tham chiếu cho thấy rõ quy mô công việc. Thời gian v1 ở các cỡ lớn không hoàn toàn tăng đều do nhiễu đo, nhưng số tham chiếu dịch tăng xấp xỉ theo bình phương n. V2 hoàn tất phần xoay với số sao chép tuyến tính.

## 5. So sánh và lựa chọn

| Tiêu chí | Giải pháp 1: pop/append | Giải pháp 2: slice/concat |
|---|---|---|
| Thời gian (Big-O) | `O(n * shift)`, xấu nhất `O(n²)` | `O(n)` |
| Bộ nhớ phụ (Big-O) | `O(n)` cho bản sao | `O(n)` cho hai lát cắt và list kết quả |
| Kết quả đo | Từ khoảng 1,69 đến 4,31 giây ở các cỡ đã đo; n=40.000 dịch khoảng 800 triệu tham chiếu | Từ 0,000127 đến 0,000453 giây; sao chép 2n tham chiếu |
| Dễ đọc, dễ bảo trì | Rất trực quan, sát mô tả lấy đầu đưa xuống cuối | Ngắn gọn; cần hiểu quy tắc cắt list và chuẩn hóa modulo |
| Phù hợp bối cảnh | Dễ kiểm chứng với hàng nhỏ; không đáp ứng hàng 100.000 và thời hạn 1 giây | Hợp với hàng lớn, thời gian tuyến tính; có tạo list trung gian theo yêu cầu trả list mới |

`next_round_message` dùng v2: hàng 100.000 người với gần 100.000 lượt được xoay trong O(n), trong khi v1 có thể phải dịch gần n²/2 tham chiếu. V2 cũng trực tiếp tạo list mới nên giữ nguyên list bảng chấm công. V1 vẫn hữu ích để minh họa thao tác hàng đợi và được giữ lại để so sánh trên dữ liệu nhỏ.

## 6. Chạy tay với 5 tài xế, k=7

`7 % 5 = 2`; do đó v1 thực hiện hai bước hiệu dụng. V2 tính trực tiếp vị trí bắt đầu là 2.

| Bước | Giải pháp 1: pop/append | Ref dịch lũy kế | Giải pháp 2: vị trí/đoạn ghi |
|---:|---|---:|---|
| 0 | `[An, Bình, Chi, Dũng, Em]` | 0 | Nguồn `[2:]` là `[Chi, Dũng, Em]`; nguồn `[:2]` là `[An, Bình]` |
| 1 | `[Bình, Chi, Dũng, Em, An]` | 4 | Ghi `Chi, Dũng, Em` vào vị trí 0–2 |
| 2 | `[Chi, Dũng, Em, An, Bình]` | 7 | Ghi `An, Bình` vào vị trí 3–4; kết quả hoàn tất |

V1 dịch tham chiếu 4+3=7 lần trong hai pop; thêm 5 tham chiếu được sao chép khi tạo list bản sao. V2 không dịch tại chỗ: sao chép 5 tham chiếu vào hai lát cắt và thêm 5 vào list ghép, tổng 10 tham chiếu sao chép. Cả hai trả list mới và giữ nguyên list ban đầu.
