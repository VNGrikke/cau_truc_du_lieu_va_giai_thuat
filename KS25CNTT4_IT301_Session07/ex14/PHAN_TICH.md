# Phân tích và thiết kế: chế độ “Phát ngược”

## 1. Input / Output

| Hàm | Đầu vào | Trả về | Danh sách sau khi gọi và các bẫy |
|---|---|---|---|
| `reversed_copy(playlist)` | Một `Playlist` liên kết đơn có `head`, `tail`, `size` | Một `Playlist` mới chứa cùng mã bài theo thứ tự ngược | Playlist gốc và các node gốc giữ nguyên; bản sao có node riêng, head/tail/size đúng. Rỗng trả Playlist rỗng; một node vẫn là một node. |
| `reverse_in_place(playlist)` | Một `Playlist` liên kết đơn | `None` | Đảo các liên kết của chính các node hiện có; không tạo node, không đổi `size`. Rỗng vẫn có head/tail None; một bài vẫn để head và tail cùng trỏ node đó. |

## 2. Giải pháp 1: tạo bản sao rồi thêm node mới vào đầu

Đọc danh sách gốc từ đầu tới cuối. Với mỗi node, tạo một node mới chứa cùng mã rồi nối node mới vào đầu Playlist đích. Khi duyệt theo chiều xuôi nhưng luôn chèn đầu, thứ tự trong bản sao tự đảo ngược; các node gốc không bị đụng tới.

Minh họa:

```text
Gốc:  ZM001 -> ZM002 -> ZM003 -> ZM004 -> None
Đích sau khi đọc ZM001:       ZM001 -> None
Đích sau khi đọc ZM002: ZM002 -> ZM001 -> None
Đích sau khi đọc ZM003: ZM003 -> ZM002 -> ZM001 -> None
Đích sau khi đọc ZM004: ZM004 -> ZM003 -> ZM002 -> ZM001 -> None
Gốc vẫn: ZM001 -> ZM002 -> ZM003 -> ZM004 -> None
```

Mã giả:

```text
copy = Playlist rỗng
current = playlist.head
trong khi current khác None:
    node_mới = Node(current.value, copy.head)
    copy.head = node_mới
    nếu copy.tail là None: copy.tail = node_mới
    tăng copy.size
    current = current.next
trả copy
```

## 3. Giải pháp 2: đảo liên kết tại chỗ

Giữ ba con trỏ: `previous_node`, `current_node` và `next_node`. Mỗi vòng lưu phần còn lại trước, đảo `current_node.next` về node trước, rồi tiến hai con trỏ. Sau vòng lặp, đầu mới là `previous_node`, còn đuôi mới là đầu cũ.

Minh họa trên `ZM001 -> ZM002 -> ZM003 -> None`:

```text
Trước: ZM001 -> ZM002 -> ZM003 -> None
Sau vòng 1: ZM001 -> None       | phần chưa xử lý: ZM002 -> ZM003 -> None
Sau vòng 2: ZM002 -> ZM001 -> None | phần chưa xử lý: ZM003 -> None
Sau vòng 3: ZM003 -> ZM002 -> ZM001 -> None
```

Mã giả:

```text
previous = None
current = playlist.head
old_head = playlist.head
trong khi current khác None:
    next_node = current.next
    current.next = previous
    previous = current
    current = next_node
playlist.head = previous
playlist.tail = old_head
```

`next_node` phải được lưu trước khi đổi `current.next`; nếu không, chương trình mất đường đi tới phần chưa đảo. Với list rỗng, các con trỏ đều None; với một node, vòng lặp chạy một lần và node đó vẫn là cả head lẫn tail.

## 4. So sánh và lựa chọn

| Tiêu chí | Giải pháp 1: bản sao | Giải pháp 2: đảo tại chỗ |
|---|---|---|
| Thời gian (Big-O) | O(n), duyệt mỗi node một lần | O(n), đổi liên kết mỗi node một lần |
| Bộ nhớ dùng thêm (Big-O) | O(n), tạo n node mới | O(1), chỉ dùng vài con trỏ |
| Giữ nguyên danh sách gốc? | Có; node mới nên không dùng chung node nào | Không; cùng node, đổi liên kết và head/tail |
| Dễ đọc, dễ bảo trì | Dễ hiểu, ít thao tác đảo liên kết | Cần theo dõi kỹ ba con trỏ và lưu `next_node` trước khi đổi link |
| Phù hợp với bối cảnh | Phù hợp nút “Xem trước” vì gốc phải giữ nguyên | Phù hợp nút “Áp dụng” vì bộ nhớ điện thoại cần tiết kiệm và danh sách phải đổi thật |

Với 10.000 bài, giải pháp 1 tạo thêm 10.000 node; giải pháp 2 tạo 0 node. Dùng giải pháp 1 cho “Xem trước”, vì người nghe cần một bản độc lập để thử thêm/xóa bài mà không ảnh hưởng danh sách phát hiện tại. Dùng giải pháp 2 cho “Áp dụng”, vì thao tác phải đổi thứ tự thật, và O(1) bộ nhớ phụ phù hợp danh sách lớn trên điện thoại.

## 5. Chạy tay: đảo tại chỗ ZM001 -> ZM002 -> ZM003

Ký hiệu `N1`, `N2`, `N3` là node chứa ZM001, ZM002, ZM003. `next_node` tạm giữ phần chưa xử lý.

| Sau vòng lặp | `previous_node` | `current_node` | `next_node` đã lưu | Liên kết sau khi cập nhật |
|---|---|---|---|---|
| Trước | None | N1 | — | N1 -> N2 -> N3 -> None |
| 1 | N1 | N2 | N2 | N1 -> None; phần còn lại N2 -> N3 -> None |
| 2 | N2 | N3 | N3 | N2 -> N1 -> None; phần còn lại N3 -> None |
| 3 | N3 | None | None | N3 -> N2 -> N1 -> None |

Kết thúc, gán `head = N3` và `tail = N1`; `tail.next` là None. `size` giữ nguyên 3. Đảo lần nữa cũng đảo chính các liên kết đó, nên thứ tự ban đầu được khôi phục.
