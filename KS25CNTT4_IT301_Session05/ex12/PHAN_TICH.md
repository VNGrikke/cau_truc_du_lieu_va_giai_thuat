# Phân tích và thiết kế: dọn danh sách đơn tại chỗ

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi bình thường | Trường hợp biên |
|---|---|---|---|
| `is_cancelled(status)` (có sẵn) | `status: str` | `bool`, không phân biệt hoa thường và bỏ khoảng trắng đầu/cuối | Ví dụ `" cancelled "` trả `True`. |
| `remove_cancelled(orders)` | `orders: list[tuple[str, str]]` | `int`: số đơn hủy đã xóa; `orders` được sửa tại chỗ, giữ thứ tự các đơn còn lại | Không có đơn hủy trả `0` và nội dung list giữ nguyên; toàn bộ bị hủy thì list rỗng. Alias ban đầu vẫn là cùng list (`is`). |
| `keep_last(orders, k)` | `orders: list`, `k: int` | `int`: số đơn bị bỏ; list tại chỗ chỉ còn tối đa k phần tử cuối, giữ thứ tự | `k >= len(orders)` trả `0`, không đổi list; `k <= 0` làm rỗng list và trả số phần tử ban đầu. Alias vẫn là cùng list. |
| `cleanup_message(orders, k)` | Cùng list đơn, số nguyên k | `str`, thông báo số đơn hủy, số đơn cũ bị bỏ và số đơn còn lại sau cả hai bước | Kết hợp các biên trên; list đầu vào vẫn được chỉnh tại chỗ. |

## 2. Bản cũ: lặp qua list rồi gọi `remove`

Với list ví dụ `[GF1, GF2(hủy), GF3(hủy), GF4, GF5, GF6(hủy), GF7]`, vòng lặp cũ đang đứng ở `GF2`. Gọi `remove(GF2)` làm list dồn trái, nên `GF3` chuyển vào đúng vị trí `GF2` vừa chiếm. Iterator sau đó tăng chỉ số và chuyển sang `GF4`; `GF3` bị bỏ qua. Cuối cùng hàm còn sót một đơn hủy.

Trong ví dụ này, thao tác xóa `GF2` ở chỉ số 1 phải dời 5 tham chiếu (`GF3` đến `GF7`) sang trái. Xóa `GF6` sau đó ở chỉ số 4 phải dời 1 tham chiếu (`GF7`). Tổng cộng 6 lần dời tham chiếu, chưa kể mỗi `remove` phải tìm đơn cần xóa. Với nhiều đơn hủy, mỗi lần xóa có thể quét và dồn gần toàn bộ phần còn lại, dẫn đến thời gian xấu nhất `O(n²)`.

## 3. Dọn một lượt bằng chỉ số đọc/ghi

`remove_cancelled` dùng hai chỉ số:

- `read_index` duyệt lần lượt mọi phần tử gốc từ đầu đến cuối.
- `write_index` chỉ tiến khi gặp đơn cần giữ; nó đánh dấu vị trí ghi kế tiếp ở đầu list.
- Đơn hủy bị bỏ qua. Đơn thường được ghi vào `orders[write_index]` nếu vị trí đọc/ghi khác nhau, sau đó `write_index` tăng.
- Khi đọc xong, phần từ `write_index` đến cuối list là phần thừa; một lần `del orders[write_index:]` xóa đoạn đó. Số xóa bằng độ dài ban đầu trừ số phần tử được giữ.

Chạy tay trên ví dụ:

| `read_index` | Đơn đọc | Quyết định | `write_index` sau bước | Các phần tử đầu list đã được chốt |
|---:|---|---|---:|---|
| 0 | GF1 | Giữ nguyên vị trí | 1 | GF1 |
| 1 | GF2 hủy | Bỏ qua | 1 | GF1 |
| 2 | GF3 hủy | Bỏ qua | 1 | GF1 |
| 3 | GF4 | Ghi vào vị trí 1 | 2 | GF1, GF4 |
| 4 | GF5 | Ghi vào vị trí 2 | 3 | GF1, GF4, GF5 |
| 5 | GF6 hủy | Bỏ qua | 3 | GF1, GF4, GF5 |
| 6 | GF7 | Ghi vào vị trí 3 | 4 | GF1, GF4, GF5, GF7 |

Cuối cùng xóa phần đuôi từ chỉ số 4, list còn `[GF1, GF4, GF5, GF7]`; đã bỏ chính xác 3 đơn hủy.

### `keep_last` có ghi đè đơn chưa dời không?

Đặt `start_index = len(orders) - keep_count`. Đọc tuần tự từ `start_index` đến cuối và ghi vị trí `read_index - start_index`. Đích luôn nhỏ hơn hoặc bằng chỉ số đọc. Khi ghi đè, chỉ những vị trí ở trước nguồn mới bị ghi; mọi phần tử nguồn ở bên phải vẫn chưa đọc và còn nguyên. Ví dụ `[A, B, C, D]`, giữ 3: đọc B ghi chỉ số 0; sau đó vẫn đọc được C ở chỉ số 2 và D ở chỉ số 3. Cuối cùng cắt phần đuôi sau `keep_count`.

## 4. Vì sao không thay list bằng list comprehension?

Đoạn `orders = [o for o in orders if not is_cancelled(o[1])]` tạo list mới và chỉ gán biến cục bộ `orders` trỏ sang list đó. Biến bên ngoài và màn hình vẫn giữ tham chiếu đến list cũ, nên `same is orders` ở caller vẫn là `True` nhưng list mà caller nhìn thấy chưa được dọn. Điều kiện bài yêu cầu vừa giữ identity vừa cập nhật nội dung; do đó cần ghi đè/cắt trên chính đối tượng list.

## 5. Chi phí cắt đuôi và dữ liệu thử

Xóa đoạn đuôi giải phóng các tham chiếu trong phần bị bỏ; nếu có `r` phần tử bị cắt thì có tối đa O(r) công việc giải phóng, và không cần dịch phần tử còn lại phía sau vì không có phần tử nào phía sau đuôi. Vì `r <= n`, chi phí này vẫn tuyến tính và không đổi Big-O của lần duyệt O(n).

| Dữ liệu | Kết quả mong đợi tính tay | Kết quả chạy thật |
|---|---|---|
| List mẫu GF1–GF7, xóa hủy liền nhau | Xóa 3; còn GF1, GF4, GF5, GF7 theo thứ tự | `3`; đúng bốn mã trên |
| Không có đơn hủy: `[(A, DONE)]` | Trả 0; list không đổi | `0`; list không đổi |
| Toàn bộ hủy: `[(A, CANCELLED), (B, cancelled)]` | Trả 2; list thành `[]` | `2`; `[]` |
| Giữ k ở biên: list `[1,2,3]`, k=5, 3, 1, 0; list `[1,2]`, k=-4 | Số bỏ lần lượt 0, 0, 2, 1, 2; kết quả lần lượt `[1,2,3]`, `[1,2,3]`, `[3]`, `[]`, `[]` | Các test biên đều khớp |
| Alias `same = orders`, sau hai hàm dọn | `same is orders` là `True`; nội dung alias thấy thay đổi | `True`; test xác nhận list giữ identity |
| 200.000 đơn với mỗi mã chia hết cho 3 bị hủy, giữ 1.000 đơn cuối | Xóa 66.667; bỏ thêm 132.333; còn 1.000, đơn đầu GF198500 | Thông báo đúng; đơn đầu `GF198500` |

Kết quả chạy kịch bản chính: ba đơn hủy được xóa; sau đó bỏ một đơn cũ khi chỉ giữ ba đơn cuối; list vẫn là cùng đối tượng. Bài test hiệu năng bao gồm cả khởi tạo dữ liệu và cleanup, với giới hạn 1 giây.

## 6. Độ phức tạp

Gọi `n` là số đơn ban đầu, `c` là số đơn bị hủy, `m = n - c` là số đơn còn sau bước đầu, và `k` là số đơn cần giữ. Ký hiệu bộ nhớ phụ không tính list đầu vào và list kết quả vốn là cùng đối tượng.

| Cách | Thời gian | Bộ nhớ phụ |
|---|---:|---:|
| Bản cũ lặp và gọi `remove` | Xấu nhất `O(n²)` do tìm kiếm và dịch list lặp lại | `O(1)` |
| `remove_cancelled` | `O(n)` để đọc từng đơn, ghi các đơn giữ lại và cắt đuôi | `O(1)` |
| `keep_last` | `O(min(max(k, 0), n) + (n-k)^+)`, tương đương `O(n)` tổng quát; chép đoạn giữ lại và cắt phần bỏ | `O(1)` |
| `cleanup_message` | `O(n + m)`, tương đương `O(n)`; gọi hai thao tác tuyến tính | `O(1)` ngoài chuỗi thông báo hằng độ dài theo số chữ số đếm |

Hai hàm dọn không tạo list phụ và chỉ quét/chép tuyến tính. Cắt phần đuôi không làm dịch phần được giữ; cùng với một lần ghi mỗi phần tử còn lại, đây là lý do xử lý 200.000 đơn trong thời gian tuyến tính.
