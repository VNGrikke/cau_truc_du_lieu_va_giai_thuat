# Phân tích và thiết kế: công thức khuyến mãi Haravan

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem giá khuyến mãi | Lựa chọn `"1"` (`str`) | In `Công thức: <công thức>` và từng dòng `<mã> \| <tên> \| <giá gốc> -> <giá KM>` | Không có nhập liệu thêm |
| 2. Đổi công thức | Lựa chọn `"2"` (`str`), chuỗi công thức (`str`) | `Đã áp dụng: <công thức chuẩn hóa>` (bỏ khoảng trắng thừa) | - Bẫy 2 (thiếu/thừa toán hạng, rỗng): `Lỗi: Biểu thức không hợp lệ`<br>- Bẫy 3 (phần lạ `%`, `-5`): `Lỗi: Biểu thức không hợp lệ`<br>- Bẫy 4 (chia cho 0): `Lỗi: Không chia được cho 0`<br>- Bẫy 5 (ra giá âm ở SP đầu tiên): `Lỗi: Giá sau khuyến mãi của <mã> bị âm` (giữ công thức cũ) |
| 3. Thử công thức với một giá | Lựa chọn `"3"`, giải pháp `"1"` hoặc `"2"`, công thức (`str`), giá gốc (`str` -> `int`) | `Kết quả: <giá KM định dạng tiền>` | - Bẫy 1 (thứ tự toán hạng `5 3 -` -> `2`, `10 3 /` -> `3`): tính đúng theo `a op b`<br>- Bẫy 2, 3, 4: giống chức năng 2 (`1 0 / +` -> `Không chia được cho 0`; `1 + 0 /` -> `Biểu thức không hợp lệ`)<br>- Bẫy 5: menu phụ sai -> `Lựa chọn không hợp lệ.`; giá gốc không phải số nguyên -> `Lỗi: Giá gốc phải là số nguyên` |
| 4. Đo so sánh hai giải pháp | Lựa chọn `"4"` (`str`) | Bảng `n \| giải pháp 1 (ms) \| giải pháp 2 (ms)` cho `n = 1000, 2000, 4000` | Không có nhập liệu thêm |
| 5. Thoát / Menu chính | Lựa chọn `"5"` hoặc chuỗi khác (`str`) | `"5"` -> `Đã lưu công thức. Tạm biệt!` và kết thúc | - Bẫy 5 (menu chính nhập sai): `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo `shop = Shop()` (3 sản phẩm mặc định, công thức ban đầu `"gia"`).
2. Lặp vô hạn:
   - In menu chính gồm 5 chức năng.
   - Đọc `choice` từ người dùng (nếu gặp `EOFError` thì thoát sạch sẽ).
   - Nếu `choice == "1"`: gọi `promo_prices(shop)` và in công thức cùng giá từng sản phẩm.
   - Nếu `choice == "2"`: đọc công thức, gọi `set_formula(shop, text)`; thành công thì in `Đã áp dụng: ...`, gặp `ValueError` thì in `Lỗi: <thông báo>` và giữ nguyên công thức cũ.
   - Nếu `choice == "3"`: in menu phụ chọn giải pháp (`1` hoặc `2`). Nếu không phải `1` hay `2` thì in `Lựa chọn không hợp lệ.` rồi quay lại menu chính. Ngược lại đọc công thức và giá gốc; ép kiểu `int` cho giá gốc (lỗi thì báo và quay lại), rồi gọi `eval_v1` hoặc `eval_v2` và in `Kết quả: ...` hoặc `Lỗi: ...`.
   - Nếu `choice == "4"`: gọi `benchmark((1000, 2000, 4000))` và in bảng thời gian theo `ms`.
   - Nếu `choice == "5"`: in `Đã lưu công thức. Tạm biệt!` và `break`.
   - Trường hợp khác: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`.

## 3. Hai giải pháp

### Giải pháp 1 (`eval_v1` — Thu gọn lặp lại trên danh sách)

- **Ý tưởng**: Chuyển công thức thành danh sách token (`to_tokens`). Lặp khi danh sách còn nhiều hơn 1 phần tử: tìm toán tử đầu tiên từ trái sang phải; kiểm tra có ít nhất 2 số đứng ngay trước nó; tính `apply(op, a, b)` và ghép thành danh sách mới thay thế bộ 3 `(a, b, op)` bằng kết quả vừa tính.
- **Chạy tay** trên `gia 3 + 2 * 1 - 4 /` với `gia = 1.000`:
  1. Danh sách ban đầu: `[1000, 3, '+', 2, '*', 1, '-', 4, '/']`
  2. Toán tử đầu tiên `+` (vị trí 2): `1000 + 3 = 1003` -> `[1003, 2, '*', 1, '-', 4, '/']`
  3. Toán tử đầu tiên `*` (vị trí 2): `1003 * 2 = 2006` -> `[2006, 1, '-', 4, '/']`
  4. Toán tử đầu tiên `-` (vị trí 2): `2006 - 1 = 2005` -> `[2005, 4, '/']`
  5. Toán tử đầu tiên `/` (vị trí 2): `2005 // 4 = 501` -> `[501]`
  6. Còn 1 phần tử là số -> kết quả `501`.
- **Mã giả**:
  ```text
  tokens <- to_tokens(text, price)
  while len(tokens) > 1:
      tìm chỉ số i đầu tiên mà tokens[i] là toán tử
      nếu không tìm thấy hoặc i < 2: báo lỗi Biểu thức không hợp lệ
      val <- apply(tokens[i], tokens[i - 2], tokens[i - 1])
      tokens <- tokens[:i - 2] + [val] + tokens[i + 1:]
  nếu tokens[0] là toán tử: báo lỗi Biểu thức không hợp lệ
  trả về tokens[0]
  ```
- **Số phần tử bị duyệt và chép theo `n`**: Với công thức gồm `n` phần tử (gồm `(n - 1) / 2` toán tử), mỗi bước thu gọn tạo một danh sách mới dài hơn ngắn dần `n - 2, n - 4, ..., 1`. Tổng số phần tử phải sao chép là `O(n^2)` (xấp xỉ `n^2 / 4`), và tổng số phần tử duyệt tìm toán tử trong trường hợp xấu nhất (toán hạng dồn về đầu, toán tử dồn về cuối) cũng là `O(n^2)`.

### Giải pháp 2 (`eval_v2` — Dùng ngăn xếp / Stack)

- **Ý tưởng**: Chuyển công thức thành danh sách token (`to_tokens`), duyệt một lượt duy nhất từ trái sang phải với một ngăn xếp `stack`: gặp số thì đẩy (`push`) vào `stack`; gặp toán tử thì lấy (`pop`) 2 số trên đỉnh (`right` trước, `left` sau), tính `apply(op, left, right)` rồi đẩy kết quả lại vào `stack`. Cuối cùng `stack` phải còn đúng 1 phần tử.
- **Chạy tay** trên `gia 3 + 2 * 1 - 4 /` với `gia = 1.000`:
  1. `1000` -> `stack = [1000]`
  2. `3` -> `stack = [1000, 3]`
  3. `+` -> pop `3`, pop `1000`, `1000 + 3 = 1003` -> `stack = [1003]`
  4. `2` -> `stack = [1003, 2]`
  5. `*` -> pop `2`, pop `1003`, `1003 * 2 = 2006` -> `stack = [2006]`
  6. `1` -> `stack = [2006, 1]`
  7. `-` -> pop `1`, pop `2006`, `2006 - 1 = 2005` -> `stack = [2005]`
  8. `4` -> `stack = [2005, 4]`
  9. `/` -> pop `4`, pop `2005`, `2005 // 4 = 501` -> `stack = [501]`
  10. Kết thúc: `len(stack) == 1` -> kết quả `501`.
- **Mã giả**:
  ```text
  tokens <- to_tokens(text, price)
  stack <- []
  for token in tokens:
      if token là toán tử:
          if len(stack) < 2: báo lỗi Biểu thức không hợp lệ
          right <- stack.pop()
          left <- stack.pop()
          stack.append(apply(token, left, right))
      else:
          stack.append(token)
  if len(stack) != 1: báo lỗi Biểu thức không hợp lệ
  trả về stack[0]
  ```
- **Số phần tử bị duyệt và chép theo `n`**: Duyệt đúng `n` phần tử một lần duy nhất; mỗi phần tử vào và ra `stack` tối đa 1 lần (không tạo lại toàn bộ danh sách). Tổng số thao tác là `O(n)`.

## 4. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ (Big-O, số đo) | `O(n^2)` — chậm nhanh chóng khi `n` tăng (41.4 ms tại `n = 4.000`) | `O(n)` — tăng tuyến tính, rất nhanh (1.1 ms tại `n = 4.000`; 200.001 phần < 1 giây) |
| Bộ nhớ phụ | `O(n)` cho danh sách `tokens` và các lát cắt tạo mới mỗi vòng lặp | `O(n)` cho danh sách `tokens` và `stack` |
| Độ dễ đọc | Trực quan giống cách tính nhẩm bằng tay trên giấy | Gọn, rõ ràng theo đúng mô hình chuẩn của biểu thức hậu tố |
| Dễ bảo trì | Dễ sửa logic cắt ghép nhưng khó tối ưu hiệu năng | Tách bạch bước đọc token và xử lý ngăn xếp, dễ mở rộng thêm toán tử |
| Phù hợp công thức dài | Không phù hợp khi ghép nhiều chương trình khuyến mãi | Rất phù hợp cho công thức dài trên hệ thống thực tế |

Phiên bản Python, máy đo: Python 3.14.5 trên Windows.

| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|
| 1.000 | 3.5 | 0.3 |
| 2.000 | 11.4 | 0.9 |
| 4.000 | 41.4 | 1.1 |

Lựa chọn và lý do: Chọn **Giải pháp 2 (`eval_v2`)** vì đạt độ phức tạp `O(n)`, cho kết quả và thông báo lỗi hoàn toàn giống Giải pháp 1 trên mọi trường hợp (kể cả thứ tự phát hiện lỗi chia cho 0), nhưng nhanh hơn hàng chục lần ở `n = 4.000` và xử lý được công thức 200.001 phần tử trong dưới 1 giây, đáp ứng tốt bài toán ghép nhiều khuyến mãi của Haravan.
