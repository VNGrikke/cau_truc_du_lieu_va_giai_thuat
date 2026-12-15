# Phân tích và thiết kế: hàng chờ phát nhạc Zing MP3

## 1. Input / Output

| Phương thức | Đầu vào | Kết quả bình thường | Trường hợp biên |
|---|---|---|---|
| `add_song(code, title)` | `code: str`, `title: str` | Chuẩn hóa mã thành chữ hoa, bỏ khoảng trắng hai đầu, nối thành `CODE - Title`, thêm node cuối hàng và trả `Đã thêm: CODE - Title` | Mã đã có trả `Bài CODE đã có trong hàng chờ.` và không đổi `size`; thêm vào hàng rỗng đặt cả `head` lẫn `tail` vào node mới. |
| `play_next()` | Không có | Gỡ node đầu và trả `Đang phát: CODE - Title` | Hàng rỗng trả `Hàng chờ đang trống, không có bài để phát.`; phát node cuối cùng đặt cả `head` và `tail` thành `None`. |
| `remove_song(code)` | `code: str`, so sánh sau khi bỏ khoảng trắng và viết hoa | Gỡ node khớp mã và trả `Đã bỏ: CODE - Title` | Không tìm thấy trả `Không tìm thấy bài CODE trong hàng chờ.` và giữ nguyên liên kết/size. Gỡ node cuối phải lùi `tail` về node trước. |
| `to_lines()` | Không có | List chuỗi đánh số từ 1 theo thứ tự phát | Hàng rỗng trả `["Hàng chờ đang trống."]`. List chỉ là giá trị kết quả hiển thị, không dùng để lưu hàng chờ. |

`size` là số node; `head` trỏ node sẽ phát tiếp theo; `tail` trỏ node cuối. Các bài hát thật được lưu trong node liên kết. `_codes` là một set phụ chỉ giữ mã đã có để kiểm tra trùng nhanh, không lưu node hay thay thế danh sách liên kết.

## 2. Gỡ node trong danh sách liên kết đơn

Khi tìm, cần giữ hai tham chiếu: `current_node` đang xét và `previous_node` đứng ngay trước nó. Khi tìm thấy node cần gỡ, bỏ qua node đó bằng cách nối node trước tới `current_node.next`.

```text
Trước: head -> [A] -> [B] -> [C] -> None
                    tail ----------------^ 
```

### Bỏ bài đầu

```text
Trước: head -> [A] -> [B] -> [C] -> None     tail = C
Sau:             head -> [B] -> [C] -> None   tail = C
```

Không có node trước (`previous_node is None`), nên gán `head = current_node.next`. Nếu A là node duy nhất, `current_node.next` là `None`; do đó cần cập nhật `tail = previous_node`, tức `None`.

### Bỏ bài giữa

```text
Trước: head -> [A] -> [B] -> [C] -> None     tail = C
Sau:   head -> [A] --------> [C] -> None     tail = C
```

Gán `previous_node.next = current_node.next`. `head` và `tail` không đổi.

### Bỏ bài cuối

```text
Trước: head -> [A] -> [B] -> [C] -> None     tail = C
Sau:   head -> [A] -> [B] -> None            tail = B
```

Sau khi nối node trước tới `None`, nếu node bị gỡ chính là `tail`, gán `tail = previous_node`. Đây là bước giúp lần thêm kế tiếp nối vào B thay vì node C đã bị gỡ.

Sau khi gỡ thành công, giảm `size` đúng một, xóa mã khỏi `_codes` và tách `current_node.next` để node đã bỏ không còn giữ chuỗi liên kết cũ.

## 3. Mã giả

### `add_song`

```text
code = bỏ khoảng trắng hai đầu và đổi thành chữ hoa
title = bỏ khoảng trắng hai đầu
nếu code đã nằm trong tập mã:
    trả thông báo bài đã có
tạo node mới chứa "code - title"
nếu tail là None:
    head = tail = node mới
ngược lại:
    tail.next = node mới
    tail = node mới
thêm code vào tập mã, tăng size
trả thông báo đã thêm
```

### `remove_song`

```text
chuẩn hóa code
previous = None; current = head
trong khi current khác None:
    nếu mã của current bằng code:
        nếu previous là None: head = current.next
        ngược lại: previous.next = current.next
        nếu current là tail: tail = previous
        giảm size, xóa code khỏi tập mã, trả thông báo đã bỏ
    previous = current
    current = current.next
trả thông báo không tìm thấy
```

## 4. Big-O thời gian

Gọi n là số bài đang chờ. Thao tác với `_codes` là O(1) trung bình; hàng chờ các bài hát vẫn được lưu bằng các node liên kết.

| Phương thức | Big-O | Lý do |
|---|---:|---|
| `add_song` | O(1) trung bình | Tra mã trùng bằng `_codes`, nối node qua `tail.next`, cập nhật `tail`; không duyệt queue. |
| `play_next` | O(1) trung bình | Cập nhật `head` sang node kế tiếp, điều chỉnh `tail` khi rỗng và xóa mã khỏi chỉ mục. |
| `remove_song` | O(n) | Có thể phải lần lượt tìm tới node cuối; khi thấy node, nối lại tối đa một liên kết. |
| `to_lines` | O(n) thời gian, O(n) cho list dòng trả về | Đi qua từng node đúng một lần để tạo dòng có số thứ tự. |

Danh sách liên kết đơn giúp thêm cuối và lấy đầu không phải dời các bài như list Python. Bỏ một bài bất kỳ vẫn cần tìm node nên mất O(n), nhưng khi đã tìm thấy, thay đổi liên kết chỉ tốn O(1).
