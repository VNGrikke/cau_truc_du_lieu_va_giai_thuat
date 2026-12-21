# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- **Họ tên:** [Điền họ tên]
- **Lớp:** [Điền lớp]
- **Link repository:** [Điền link repository]
- **Máy đo (CPU, hệ điều hành) và phiên bản Python:** Intel Core i5-13450HX, Windows 11 (build 26300), Python 3.14.5.

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
|---|---|---|---|---|
| Hàng xe chờ (FR-01, FR-05) | LinkedQueue, danh sách liên kết đơn có head và tail | Thêm cuối, lấy đầu, đếm: O(1); duyệt để hiển thị: O(n) | Giữ thứ tự đến và lấy đầu nhanh | list với pop(0) cần dịch các phần tử còn lại, O(n) |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | Hai LinkedQueue và bộ đếm lượt ưu tiên liên tiếp | Gọi xe: O(1); thêm xe gồm kiểm tra trùng: O(n) | Giữ FIFO trong từng hàng, cho xe thường một lượt sau 3 lượt ưu tiên khi cả hai hàng còn xe | Một hàng duy nhất cần tìm xe phù hợp khi chọn theo mức ưu tiên |
| Xe rời hàng chờ (FR-07) | Duyệt và nối lại các node trong LinkedQueue | Tìm và bỏ xe: O(n) | Dùng lại hàng hiện có, cập nhật head, tail và kích thước | Chỉ dùng dict không tự biểu diễn thứ tự FIFO |
| Lịch sạc có Hoàn tác, Làm lại (FR-03) | list lưu lịch và hai LinkedStack lưu lịch sử, thao tác làm lại | Push/pop stack: O(1); tìm, xóa hoặc chèn lại trong list: O(n) | Lưu vị trí khi huỷ để khôi phục đúng thứ tự | Lưu toàn bộ bản sao lịch sau mỗi thao tác tốn thêm bộ nhớ |
| Danh sách 5 xe vừa gọi (FR-06) | deque(maxlen=5) | Thêm cuối: O(1); duyệt tối đa 5 xe: O(1) | Tự bỏ phần tử cũ nhất khi đầy | list cần tự kiểm tra và xóa phần tử đầu khi vượt giới hạn |
| Tính tiền theo bậc (FR-08) | Bảng giá dạng list các cặp hạn mức, đơn giá; hàm đệ quy | Tính qua b bậc: O(b²) trong bản hiện tại do cắt list; ngăn xếp đệ quy O(b) | Dễ đọc và thay đổi mức giá; bảng hiện có 3 bậc | Viết riêng công thức từng bậc khó mở rộng khi thay bảng giá |

## 2. Độ phức tạp các phương thức

| Phương thức | Big-O (xấu nhất) | Lý do (một câu) |
|---|---|---|
| LinkedQueue.enqueue | O(1) | Nối node mới trực tiếp qua tail. |
| LinkedQueue.dequeue | O(1) | Di chuyển head và cập nhật tail nếu hàng rỗng. |
| LinkedQueue.roi_hang | O(n) | Có thể phải duyệt toàn bộ hàng để tìm giá trị. |
| LichSac.huy_lich | O(n) | Tìm vị trí và xóa phần tử trong list có thể cần duyệt hoặc dịch phần tử. |
| LichSac.hoan_tac (thao tác huỷ) | O(n) | Chèn biển số trở lại vị trí cũ có thể phải dịch các phần tử phía sau. |
| TramSac.xe_den | O(n) | Kiểm tra biển số trùng bằng cách duyệt hai hàng trước khi thêm. |
| TramSac.goi_xe | O(1) | Kiểm tra đầu hàng, bộ đếm và lấy một xe bằng dequeue. |

## 3. Số đo hiệu năng (chức năng 10 trên máy của bạn)

```text
n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)
20000 | 446.5 | 2.8 | 0.7
40000 | 1676.0 | 8.4 | 3.0
80000 | 7701.8 | 9.2 | 2.4
```

Khi n tăng gấp đôi, thời gian của list tăng khoảng 3,8 và 4,6 lần vì mỗi lần pop(0) phải dịch các phần tử còn lại, khiến tổng thời gian lấy hết hàng là O(n²). LinkedQueue tăng khoảng 3,0 và 1,1 lần, còn deque tăng khoảng 4,3 và 0,8 lần trong lần đo này. Hai cấu trúc sau có tổng thời gian lý thuyết O(n), nhưng mỗi cách chỉ được đo một lần nên số đo ngắn dễ dao động theo tải máy và cách làm tròn. Với VoltGo, deque phù hợp khi ưu tiên tốc độ hàng đợi có sẵn trong Python, còn LinkedQueue phù hợp với yêu cầu tự cài đặt cấu trúc dữ liệu của dự án.

## 4. Phân tích mã do AI sinh (ai_thong_ke.py)

| Hàm | Đúng/Sai với yêu cầu | Big-O | Giải thích |
|---|---|---|---|
| ai_tong_kwh | Đúng với danh sách phiên có trường kwh hợp lệ | O(n) | Cộng kWh của từng phiên một lần, danh sách rỗng trả 0. |
| ai_bo_phien_xong | Sai | O(n²) | Xóa ngay trong lúc duyệt làm bỏ sót phiên liền kề và thay đổi danh sách đầu vào; remove còn có thể tìm và dịch phần tử. |
| ai_dem_luot | Đúng với danh sách biển số dạng chuỗi | O(n²) | Giữ thứ tự xuất hiện đầu tiên nhưng tạo danh sách kiểm tra và gọi count nhiều lần. |
