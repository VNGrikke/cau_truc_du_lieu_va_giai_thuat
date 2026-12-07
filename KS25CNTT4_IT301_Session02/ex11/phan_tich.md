# Phân tích và thiết kế: giảm giá hàng loạt

## 1. Input / Output

Các đầu vào được hiểu theo đề: `price` là số nguyên không âm (đồng), `prices` là list các số nguyên không âm, và `percent` là số nguyên. Phần trăm hợp lệ nằm trong khoảng từ 1 đến 90.

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Hành vi với các bẫy |
|---|---|---|---|
| `discounted_price(price, percent)` | `price: int`, `percent: int` | Một `int`, giá đã giảm, làm tròn xuống nghìn và tối thiểu 1.000 | `percent` ngoài 1..90 gây `ValueError` với đúng thông báo đề bài. Giá 1.500đ sau giảm 15% là 1.000đ. |
| `apply_discount_in_place(prices, percent)` | `prices: list[int]`, `percent: int` | `None`; cập nhật từng phần tử trên chính list đã nhận | `percent` sai gây `ValueError` ngay tại lần gọi `discounted_price` đầu tiên, trước khi phần tử đầu tiên được gán; vì vậy không có trạng thái giảm dở. List rỗng vẫn trả về `None`. |
| `discounted_copy(prices, percent)` | `prices: list[int]`, `percent: int` | Một `list[int]` mới, cùng thứ tự; list cũ không đổi | `percent` sai gây `ValueError` khi tính phần tử đầu tiên. List rỗng cho `[]`; list gốc luôn được giữ nguyên. |
| `total_after_discount(prices, percent)` | `prices: list[int]`, `percent: int` | Một `int` là tổng các giá sau giảm | `percent` sai gây `ValueError` khi tính phần tử đầu tiên. List rỗng cho tổng `0`. Không tạo list trung gian. |

## 2. Công thức làm tròn xuống đến nghìn đồng

Chỉ dùng số nguyên, tính giá sau giảm chưa làm tròn bằng `price * (100 - percent) // 100`. Sau đó bỏ phần lẻ dưới nghìn với `(discounted // 1000) * 1000`, rồi lấy giá lớn hơn giữa kết quả và `1000` để áp dụng giá sàn.

| Giá gốc | Phép tính sau giảm 15% | Sau làm tròn xuống nghìn và áp giá sàn |
|---:|---:|---:|
| 259.000 | `259000 * 85 // 100 = 220150` | `220000` |
| 99.000 | `99000 * 85 // 100 = 84150` | `84000` |
| 1.500 | `1500 * 85 // 100 = 1275` | `1000` |

## 3. Các list trong bộ nhớ sau mỗi hàm

Ký hiệu `L_cũ` là list giá ban đầu. Các biến bên ngoài hàm vẫn trỏ tới cùng list đó.

### `apply_discount_in_place(prices, 15)`

```text
Trước:  prices ──┐
         caller ──┴──> L_cũ [259000, 99000, 1490000, 1500]

Sau:    prices ──┐
         caller ──┴──> L_cũ [220000, 84000, 1266000, 1000]
         list mới: không có
```

### `discounted_copy(prices, 15)`

```text
Sau:    prices ──┐
         caller ──┴──> L_cũ [259000, 99000, 1490000, 1500]
         result ─────> L_mới [220000, 84000, 1266000, 1000]
```

Hai list tách biệt, có cùng số phần tử và tương ứng theo vị trí.

### `total_after_discount(prices, 15)`

```text
Sau:    prices ──┐
         caller ──┴──> L_cũ [259000, 99000, 1490000, 1500]
         total = 1571000 (một số nguyên, không phải list)
         list mới: không có
```

## 4. Độ phức tạp

Với `n` là số sản phẩm:

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---:|---:|
| `discounted_price` | `O(1)` | `O(1)` |
| `apply_discount_in_place` | `O(n)` | `O(1)` — ghi đè từng phần tử, không tạo list giá mới |
| `discounted_copy` | `O(n)` | `O(n)` — tạo list kết quả gồm n giá |
| `total_after_discount` | `O(n)` | `O(1)` — chỉ giữ biến cộng dồn |

Với 200.000 sản phẩm, `discounted_copy` tạo thêm list có 200.000 phần tử. Màn hình “Áp dụng” cần cập nhật list gốc nên dùng vòng lặp gán theo chỉ số. Nếu gọi `discounted_copy` rồi gán đè, chương trình sẽ tạo thêm một list 200.000 giá trước khi bỏ tham chiếu đến list cũ, tốn bộ nhớ `O(n)` không cần thiết.

## 5. Số lần kiểm tra percent; list có bị giảm giá dở dang không?

`discounted_price` kiểm tra `percent` một lần ở đầu mỗi lần gọi. Vì `discounted_copy` gọi hàm này một lần cho mỗi phần tử, với 200.000 sản phẩm sẽ có 200.000 lần kiểm tra. Việc kiểm tra thêm một số phép so sánh hằng số trong mỗi vòng không làm đổi Big-O: thời gian vẫn là `O(n)`.

Nếu `percent` sai khi áp dụng tại chỗ, lần tính giá đầu tiên ném `ValueError` trước khi phép gán đầu tiên diễn ra. Do `percent` giữ nguyên trong suốt lời gọi, hàm không thể cập nhật một vài phần tử rồi mới gặp lỗi ở các phần tử sau; list không bị giảm một nửa.
