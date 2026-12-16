# Phân tích và thiết kế CellphoneS Pre-order CLI

## 1. Input và Output

Danh sách liên kết đơn giữ khách theo thứ tự nhận máy. `head` trỏ khách đầu, `tail` trỏ khách cuối. Mã khách được bỏ khoảng trắng hai đầu và viết hoa. Vị trí nhập bắt đầu từ 1, chỉ số trong `PreorderList` bắt đầu từ 0.

| Chức năng | Input | Output và trường hợp biên |
|---|---|---|
| Xem toàn bộ | Chọn 1, rồi 1 | Chuỗi từ `to_text()`, tổng số khách. Danh sách rỗng có chuỗi `None`, tổng 0. |
| Xem trang | Chọn 1, rồi 2, vị trí bắt đầu | Các cặp (vị trí, mã) của tối đa 3 khách. Trang ở vị trí n - 1 chỉ có 2 khách. Vị trí sai báo lỗi theo giới hạn n. |
| Đặt cọc | Mã khách dạng KH và 3 chữ số | Thêm cuối, trả (mã, vị trí mới). Mã sai báo `Mã khách phải có dạng KH và 3 chữ số`, mã trùng báo `Khách <mã> đã có trong danh sách`. |
| Chèn ưu tiên | Mã khách, vị trí 1 đến n + 1 | Trả (mã, vị trí). Kiểm tra mã trước vị trí. Chèn đầu, giữa hoặc cuối đều cập nhật liên kết. |
| Hủy suất | Vị trí 1 đến n | Trả (mã đã hủy, vị trí). Hủy đầu cập nhật head, hủy cuối cập nhật tail. Danh sách rỗng báo `Danh sách đặt cọc đang trống`. |
| Thoát | Chọn 5 | In `Đã lưu danh sách đặt cọc. Tạm biệt!` và kết thúc. |

Vị trí không phải số nguyên báo `Vị trí phải là số nguyên`. Vị trí ngoài khoảng báo `Vị trí phải từ 1 đến <giới hạn>`. Menu chính sai báo `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`, menu xem sai báo `Lựa chọn không hợp lệ.`. Menu thêm tiền tố `Lỗi: ` vào thông báo lỗi dữ liệu rồi tiếp tục.

## 2. Luồng chương trình

1. Tạo danh sách mẫu KH101 đến KH105.
2. In menu và đọc lựa chọn.
3. Xem toàn bộ bằng `to_text` và `count`, hoặc đọc vị trí rồi gọi `page`.
4. Khi đặt cọc, kiểm tra mã rồi thêm cuối. Khi chèn ưu tiên, kiểm tra mã trước, sau đó kiểm tra vị trí và chèn.
5. Khi hủy, kiểm tra danh sách rỗng, kiểm tra vị trí rồi xóa node tương ứng.
6. In kết quả hoặc thông báo lỗi và quay lại menu. Chọn 5 hoặc hết đầu vào thì kết thúc.

## 3. Sơ đồ con trỏ

Ban đầu có ba node.

```text
head -> [A] -> [B] -> [C] -> None
                      ^
                     tail
```

Chèn X ở vị trí 1. Cho X trỏ tới head cũ, sau đó cập nhật head. Tail giữ nguyên.

```text
head -> [X] -> [A] -> [B] -> [C] -> None
                             ^
                            tail
```

Chèn X ở vị trí 2. Cho X trỏ tới B, rồi cho A trỏ tới X.

```text
head -> [A] -> [X] -> [B] -> [C] -> None
                             ^
                            tail
```

Chèn X ở vị trí n + 1. Cho tail cũ trỏ tới X rồi cập nhật tail.

```text
head -> [A] -> [B] -> [C] -> [X] -> None
                             ^
                            tail
```

Với danh sách rỗng, node mới là cả head và tail.

Hủy vị trí n trong danh sách A, B, C. Cho B trỏ tới None rồi cập nhật tail về B.

```text
Trước  head -> [A] -> [B] -> [C] -> None  tail = C
Sau    head -> [A] -> [B] -> None       tail = B
```

Khi hủy đầu, head chuyển sang node kế. Nếu hủy node duy nhất, đặt cả head và tail thành None.

## 4. Số node đi qua và Big-O

Gọi n là số node, k là vị trí tính từ 1. Các chi phí dưới đây tính theo số node, chưa tính độ dài chuỗi mã.

| Phương thức | Số node đi qua | Thời gian |
|---|---|---|
| `count()` | n node | O(n) |
| `add_last()` | Không duyệt, dùng tail | O(1) |
| `get(index)` | Đi index liên kết từ head | O(n) xấu nhất |
| `insert_at(k - 1, value)` | 0 nếu k = 1, nếu không tới node thứ k - 1 | O(n) xấu nhất, O(1) ở đầu |
| `remove_at(k - 1)` | 1 node nếu k = 1, nếu không tới node thứ k và node trước | O(n) xấu nhất, O(1) ở đầu |
| `page` | Đếm n node để kiểm tra vị trí, đi tới vị trí bắt đầu rồi đọc tối đa 3 node | O(n) |

Các hàm đặt cọc và chèn còn duyệt để kiểm tra mã trùng. Vì vậy toàn bộ thao tác nghiệp vụ có thể tốn O(n), dù nối node cuối qua tail chỉ tốn O(1).

## 5. So với list Python

Chèn ở đầu danh sách liên kết cần đổi head và nối node mới, tốn O(1) cho thao tác liên kết. List Python phải dời n tham chiếu để tạo chỗ ở đầu, tốn O(n). Khi truy cập vị trí bất kỳ, list Python có thể đọc theo chỉ số trong O(1), còn danh sách liên kết phải đi từ head.
