## 1. Bộ dữ liệu thử

Ký hiệu A3 là `("A", 3)`, dấu cách phân tách các đánh giá theo thứ tự gửi. Dự đoán dựa trên đặc tả, viết trong `CASES` trước khi chạy mã AI. Kết quả sau sửa giống nhau ở cả hai hàm. Mỗi lần chạy dùng một bản sao của đầu vào.

| STT | Dữ liệu | Kết quả đúng (dự đoán trước) | Kết quả mã AI | Lỗi lộ ra | Sau khi sửa |
|---|---|---|---|---|---|
| 1 | A3 B5 | B5 A3 | A3 B5 | Biên j, dùng chung list | B5 A3 |
| 2 | A5 B4 C4 D4 | A5 B4 C4 D4 | A5 D4 C4 B4 | Không ổn định, dùng chung list | A5 B4 C4 D4 |
| 3 | A5 B3 C4 | A5 C4 B3 | A5 C4 B3 | Sai hợp đồng list mới, thứ tự list gốc bị đổi | A5 C4 B3 |
| 4 | A1 B2 C3 | C3 B2 A1 | A1 C3 B2 | Biên j, dùng chung list | C3 B2 A1 |
| 5 | A5 B5 | A5 B5 | A5 B5 | Dùng chung list, lỗi <= bị biên j che khuất | A5 B5 |
| 6 | A5 B4 C4 | A5 B4 C4 | A5 C4 B4 | Không ổn định, dùng chung list | A5 B4 C4 |
| 7 | A3 B5 C4 | B5 C4 A3 | A3 B5 C4 | Biên j, dùng chung list | B5 C4 A3 |
| 8 | [] | [] | [] | Trả chính list đầu vào | [] |
| 9 | A2 | A2 | A2 | Trả chính list đầu vào | A2 |

Ở cả 9 ca, kết quả AI là cùng đối tượng với đầu vào. Ví dụ ca 3, list truyền vào sau gọi là A5 C4 B3, trong khi hai hàm sửa để nguyên A5 B3 C4. Với ca 1 và 2, list đầu vào sau gọi lần lượt là A3 B5 và A5 D4 C4 B4.

### Đối chiếu ngẫu nhiên

Hàm `expected_reviews` duyệt năm mức sao từ 5 xuống 1, mỗi mức duyệt đầu vào từ trái sang phải. Dùng `random.Random(15015)`, 1.000 list dài 0–20, sao chọn đều từ 1–5, mã đánh giá duy nhất trong mỗi list. Mã AI sai thứ tự **844/1.000** list. Việc đếm này chỉ xét giá trị kết quả, chưa tính lỗi trả cùng đối tượng. Cả hai hàm sửa khớp kết quả tham chiếu và giữ nguyên đầu vào ở cả 1.000 list.

## 2. Phân tích từng lỗi

### Lỗi 1 — Không xét phần tử ở chỉ số 0

Dòng `while j > 0 and result[j][1] <= current[1]` dừng khi j bằng 0. Bước tìm vị trí chèn phải xét cả phần tử đầu. Khi đánh giá mới nhiều sao hơn toàn bộ đoạn đã xếp, nó phải được chèn ở vị trí 0.

Chạy tay ca ngắn nhất A3 B5.

| i | j | Phép so sánh | List sau bước |
|---|---|---|---|
| 1 | 0 | `0 > 0` sai, bỏ qua so sánh sao | A3 B5 |
| 1 | 0 | Gán current vào j+1 = 1 | A3 B5 |

Bản sửa dùng `j >= 0`. Với điều kiện sao `result[j][1] < current[1]`, A3 dịch sang phải và B5 được đặt ở 0.

### Lỗi 2 — Dịch cả đánh giá bằng sao

Cũng ở dòng `while`, toán tử `<=` dịch đánh giá bằng sao sang phải. Bước dịch phải chỉ di chuyển đánh giá ít sao hơn current. Nếu dịch phần tử bằng sao, đánh giá gửi sau sẽ vượt lên trước. Do lỗi 1, cần ít nhất ba phần tử để thấy lỗi ổn định trong mã gốc.

Chạy tay ca A5 B4 C4.

| i | j | Phép so sánh | List sau bước |
|---|---|---|---|
| 1 | 0 | `0 > 0` sai | A5 B4 C4 |
| 1 | 0 | Gán B4 vào vị trí 1 | A5 B4 C4 |
| 2 | 1 | `1 > 0` và `4 <= 4` đúng, dịch B4 sang vị trí 2 | A5 B4 B4 |
| 2 | 0 | `0 > 0` sai | A5 B4 B4 |
| 2 | 0 | Gán C4 vào vị trí 1 | A5 C4 B4 |

Dùng `<` để giữ B4 trước C4. Biến current đã lưu C4 trước khi dịch.

### Lỗi 3 — Dùng chung list đầu vào

Dòng `result = reviews` chỉ gán thêm tên cho cùng đối tượng. Các phép gán `result[j + 1] = ...` trong bước dịch và chèn sửa trực tiếp list của tab Mới nhất. Dùng `reviews.copy()` trước khi chèn. Sao chép nông đủ vì hàm chỉ sắp lại các bộ đánh giá và không sửa chúng.

Ca ngắn nhất lộ lỗi cùng đối tượng là [] và không có vòng lặp. Để thấy thứ tự đầu vào bị đổi, ca ngắn nhất là A5 B3 C4.

| i | j | Phép so sánh | List result và reviews sau bước |
|---|---|---|---|
| — | — | `result = reviews` tạo bí danh | A5 B3 C4 |
| 1 | 0 | `0 > 0` sai, chèn B3 ở 1 | A5 B3 C4 |
| 2 | 1 | `1 > 0` và `3 <= 4` đúng, dịch B3 | A5 B3 B3 |
| 2 | 0 | `0 > 0` sai | A5 B3 B3 |
| 2 | 0 | Chèn C4 ở 1 | A5 C4 B3 |

## 3. Đánh giá lời giải thích của AI

- “Hàm dùng Insertion sort” đúng về cấu trúc. Nhận xét tối ưu cho dữ liệu gần xếp xong có cơ sở với Insertion sort đúng, vì số lần dịch phụ thuộc số cặp nghịch thế. Mã gốc chưa đáp ứng đặc tả.
- “<= bảo đảm đánh giá cùng số sao giữ đúng thứ tự gửi” sai. Ca 2 và 6 đảo thứ tự. Cần so sánh nghiêm ngặt và sửa biên.
- “Hàm trả về list mới nên không ảnh hưởng tab Mới nhất” sai. Phép gán không sao chép list.
- “Ba test đã bao phủ mọi trường hợp” sai. List đã xếp và list một phần tử không buộc dịch. Ca chèn vào giữa có phần tử đầu giữ vị trí nên không kiểm tra chèn lên đầu. Không ca nào có sao bằng nhau hay kiểm tra list đầu vào sau gọi. Cả ba chỉ so sánh giá trị trả về nên đều xanh.

## 4. Nhật ký giữ – sửa – loại bỏ

| Phần mã | Giữ / Sửa / Bỏ | Lý do |
|---|---|---|
| Vòng `for` từ 1 | Giữ | Mỗi vòng mở rộng đoạn đầu đã xếp |
| Lưu `current`, giảm j, chèn tại j+1 | Giữ | Bảo toàn phần tử đang chèn khi dịch |
| `result = reviews` | Sửa | Dùng `reviews.copy()` |
| `j > 0` | Sửa | Dùng `j >= 0` để xét đầu list |
| So sánh `<=` | Bỏ | Thay bằng `<` để giữ thứ tự khi bằng sao |

## 5. Giải pháp thứ hai

`sort_reviews_v2` tạo năm nhóm tương ứng 1–5 sao. Duyệt đầu vào theo thứ tự gửi, thêm từng đánh giá vào nhóm sao tương ứng. Ghép các nhóm từ 5 xuống 1 vào list mới. Thứ tự trong từng nhóm giữ nguyên vì thêm vào cuối. Đầu vào hợp lệ có số sao từ 1 đến 5 như đặc tả.

## 6. So sánh hai giải pháp

| Tiêu chí | Insertion đã sửa | Gom nhóm theo sao |
|---|---|---|
| Thời gian tốt nhất, xấu nhất | Θ(n), Θ(n²); tốt nhất khi đã giảm dần | Θ(n + 5), Θ(n + 5), tức Θ(n) |
| Bộ nhớ | Θ(n) cho list kết quả, O(1) phụ ngoài kết quả | Θ(n + 5) phụ cho nhóm và Θ(n) cho kết quả |
| Đo 10.000 đánh giá | 4,548 / 4,339 / 0,875 giây | 0,000530 / 0,000599 / 0,000477 giây |
| Dễ đọc, bảo trì | Ngắn, cần chú ý biên và dấu so sánh | Dễ kiểm tra theo từng nhóm, phụ thuộc miền 5 mức sao |
| Phù hợp bối cảnh | Hữu ích với list nhỏ hoặc gần xếp xong | Phù hợp hàng nghìn đánh giá và nhiều trường hợp bằng sao |

Đo bằng `timeit.repeat`, mỗi lượt một lần gọi, ba lượt, trên Python 3.15.3 Windows. Dữ liệu 10.000 đánh giá sinh bằng seed 15015, cùng list cho cả hai hàm. Thời gian có dao động lớn giữa các lượt Insertion, nên các số đo chỉ mang tính tham khảo trên máy chạy. Giá trị nhỏ nhất lần lượt khoảng 0,875 giây và 0,000477 giây. Chạy `python kiem_chung.py` để đo lại.

Tôi chọn **gom nhóm theo sao** cho trang sản phẩm vì thời gian tuyến tính và giữ thứ tự tự nhiên. Vẫn giữ Insertion đã sửa theo yêu cầu bài tập.
