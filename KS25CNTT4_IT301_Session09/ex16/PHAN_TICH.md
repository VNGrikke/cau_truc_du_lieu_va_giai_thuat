# Phân tích và thiết kế bộ giải nén lệnh robot

## 1. Input và Output

| Hàm | Input | Kết quả hợp lệ | Dữ liệu lỗi |
|---|---|---|---|
| `decode_v1(commands)` | Chuỗi gồm L, R, U, D, chữ số và ngoặc vuông | Trả chuỗi lệnh đã giải nén đầy đủ. Chuỗi rỗng trả chuỗi rỗng. | Ném `ValueError("Chuỗi lệnh không hợp lệ")` nếu sai cú pháp hoặc input không phải chuỗi. |
| `decode_v2(commands)` | Cùng định dạng | Trả cùng kết quả với v1. | Cùng thông báo ValueError. |
| `route_message(commands)` | Chuỗi nén | Trả số bước và tối đa 12 bước đầu. Nếu dài hơn 12, thêm `...`. | Trả `Từ chối: Chuỗi lệnh không hợp lệ`. |

Số lặp phải là số nguyên dương ngay trước dấu `[`. Số có nhiều chữ số được chấp nhận. Phần trong ngoặc có thể rỗng nên `2[]` giải thành chuỗi rỗng. Ngoặc phải cân bằng. Các trường hợp `[R]`, `0[R]`, `3R`, ký tự lạ và số đứng ở cuối đều không hợp lệ.

## 2. Giải pháp 1: stack các cặp buffer và số lặp

Khi gặp một số và dấu ngoặc mở, đẩy buffer hiện tại cùng số lần lặp lên stack rồi bắt đầu buffer con. Khi gặp ngoặc đóng, nối buffer con đã nhân số lần lặp vào buffer cha. Cách làm không dùng đệ quy nên xử lý được độ sâu lớn.

Ví dụ `2[L3[R]]D`: stack lần lượt lưu `(buffer rỗng, 2)`, rồi `(buffer chứa L, 3)`. Gặp ngoặc đóng trong cùng tạo `RRR`, nối với L thành `LRRR`, rồi nhân đôi thành `LRRRLRRR`; thêm D cho kết quả cuối.

Mã giả:

```text
current = buffer rỗng
frames = stack rỗng
đọc lần lượt từng ký tự:
    nếu là hướng: thêm vào current
    nếu là số:
        đọc trọn số, kiểm tra số dương và ký tự tiếp theo là '['
        đẩy (current, số) lên frames
        current = buffer rỗng
    nếu là ']':
        nếu frames rỗng: báo chuỗi sai
        lấy (parent, số) khỏi frames
        thêm current * số vào parent
        current = parent
    ký tự khác: báo chuỗi sai
nếu frames còn phần tử: báo thiếu ']'
trả current đã ghép
```

## 3. Giải pháp 2: hai stack song song

Giải pháp này tách dữ liệu stack thành hai stack: một stack chứa số lần lặp, stack còn lại chứa buffer cha. Khi đóng ngoặc, lấy số và buffer tương ứng ở cùng độ sâu, nhân buffer con rồi thêm vào buffer cha. Việc tách hai loại dữ liệu giúp thấy rõ trạng thái của mỗi mức lồng.

Với `2[L3[R]]D`, hai stack sau khi đọc `2[` là `repeat_stack=[2]` và `buffer_stack=[[]]`. Sau `3[`, chúng lần lượt là `[2, 3]` và `[[], ["L"]]`. Đóng ngoặc trong cùng trả RRR vào buffer L; đóng ngoặc ngoài trả LRRRLRRR vào buffer gốc; ký tự D được thêm cuối.

Mã giả:

```text
current = buffer rỗng
repeat_stack = stack rỗng
buffer_stack = stack rỗng
đọc lần lượt từng ký tự:
    nếu là hướng: thêm vào current
    nếu là số:
        đọc trọn số dương, yêu cầu ký tự kế tiếp là '['
        đẩy số vào repeat_stack
        đẩy current vào buffer_stack
        current = buffer rỗng
    nếu là ']':
        nếu repeat_stack rỗng: báo chuỗi sai
        inner = ghép current
        current = lấy buffer cha
        thêm inner * số vừa lấy vào current
    ký tự khác: báo chuỗi sai
nếu còn số lặp chưa đóng: báo thiếu ']'
trả current đã ghép
```

## 4. Đo thời gian và số thao tác

Đo bằng `timeit`, thời gian trung bình mỗi lần gọi. Chuỗi lồng độ sâu d được tạo bởi `"1[" * d + "R" + "]" * d`. Biến đếm `steps` tăng một lần mỗi khi parser tiêu thụ một ký tự nguồn. Các ký tự của chuỗi số và dấu ngoặc mở cũng được tiêu thụ trong nhánh đọc số. Vì vậy số đếm ở cả hai giải pháp bằng độ dài input.

| Input | Độ dài input / steps mỗi giải pháp | v1 (ms) | v2 (ms) |
|---|---:|---:|---:|
| Lồng 1.000 tầng | 3.001 | 0,7566 | 0,7751 |
| Lồng 2.000 tầng | 6.001 | 1,3087 | 1,0834 |
| Lồng 4.000 tầng | 12.001 | 3,7131 | 3,2949 |
| Phẳng 100.000 lệnh R | 100.000 | 8,0220 | 8,0576 |

Mỗi ký tự input chỉ được tiêu thụ một lần. Ví dụ cách đặt bộ đếm khi đo:

```python
steps = 0
# Mỗi khi parser tiến qua một ký tự nguồn:
steps += 1
```

Số đo phụ thuộc máy và tải hệ thống. Máy đo là Windows 11 64-bit, CPython 3.14.5, AMD64. Không lấy được tên model CPU từ môi trường đo.

## 5. So sánh hai giải pháp

Gọi n là số ký tự nén, m là số ký tự sau giải nén, d là độ sâu ngoặc. Cả hai cách đọc input một lượt. Việc tạo kết quả đầy đủ cần ít nhất O(m) thời gian và bộ nhớ để lưu m ký tự.

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian | O(n + m) | O(n + m) |
| Bộ nhớ phụ | O(d + m), gồm stack và kết quả | O(d + m), gồm hai stack và kết quả |
| Kết quả đo | Khoảng 0,76–8,02 ms trong bộ đo này | Khoảng 0,78–8,06 ms trong bộ đo này |
| Dễ đọc, dễ bảo trì | Một stack lưu cặp trạng thái liên quan | Hai stack song song, phải giữ độ dài hai stack đồng bộ |
| Phù hợp bối cảnh | Chịu lồng sâu, stack frame gom trạng thái mỗi mức | Chịu lồng sâu, trạng thái số và buffer tách riêng, dễ kiểm tra riêng từng loại |

Chọn giải pháp 2 cho `route_message`, với cách duyệt tóm tắt bằng stack các frame. Hàm vẫn quét và xác thực toàn chuỗi, nhưng chỉ giữ tối đa 12 ký tự đầu cùng độ dài. Nhờ vậy chuỗi nén lồng 3.000 tầng không gây giới hạn đệ quy và không cần dựng toàn bộ kết quả khi giao diện chỉ hiển thị tối đa 12 lệnh.

## 6. Chạy tay trên `2[L3[R]]D`

### Giải pháp 1

| Ký tự đọc | Stack `(buffer cha, số)` | Buffer hiện tại |
|---|---|---|
| Bắt đầu | `[]` | `""` |
| `2[` | `[("", 2)]` | `""` |
| `L` | `[("", 2)]` | `"L"` |
| `3[` | `[("", 2), ("L", 3)]` | `""` |
| `R` | `[("", 2), ("L", 3)]` | `"R"` |
| `]` | `[("", 2)]` | `"LRRR"` |
| `]` | `[]` | `"LRRRLRRR"` |
| `D` | `[]` | `"LRRRLRRRD"` |

### Giải pháp 2

| Ký tự đọc | `repeat_stack` | `buffer_stack` | Buffer hiện tại |
|---|---|---|---|
| Bắt đầu | `[]` | `[]` | `""` |
| `2[` | `[2]` | `[""]` | `""` |
| `L` | `[2]` | `[""]` | `"L"` |
| `3[` | `[2, 3]` | `["", "L"]` | `""` |
| `R` | `[2, 3]` | `["", "L"]` | `"R"` |
| `]` | `[2]` | `[""]` | `"LRRR"` |
| `]` | `[]` | `[]` | `"LRRRLRRR"` |
| `D` | `[]` | `[]` | `"LRRRLRRRD"` |

Hai decoder lặp có thể đi qua ít nhất 3.000 tầng mà không bị giới hạn ngăn xếp lời gọi hàm. `route_message` cũng duyệt lặp, nên độ sâu không làm tăng tầng gọi đệ quy.
