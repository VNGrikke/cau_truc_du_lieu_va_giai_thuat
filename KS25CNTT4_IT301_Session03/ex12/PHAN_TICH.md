# Phân tích và thiết kế: nén trạng thái

## 1. Input / Output

| Hàm | Đầu vào | Kết quả trả về và trường hợp đặc biệt |
|---|---|---|
| `clean(status)` (có sẵn) | `status: str` | Chuỗi đã bỏ khoảng trắng hai đầu và viết hoa. Ví dụ `"ok "` → `"OK"`. |
| `compress(statuses)` | `statuses: list[str]` | List các tuple `(str, int)` theo thứ tự thời gian; chỉ gộp trạng thái liền nhau. `[]` → `[]`; `["ok ", " OK", "Ok"]` → `[("OK", 3)]`; `["OK", "FAIL", "OK"]` giữ ba nhóm. Không sửa list đầu vào. |
| `longest_fail_streak(statuses)` | `statuses: list[str]` | Số nguyên không âm. Chuẩn hóa trước khi so sánh; không có FAIL trả `0`; FAIL bị ngắt bởi trạng thái khác bắt đầu chuỗi mới. `["FAIL", "OK", "FAIL", "FAIL"]` → `2`. |
| `summary(statuses)` | `statuses: list[str]` | Chuỗi hiển thị các nhóm theo thứ tự, dạng `OK x2, FAIL x1`. Nếu FAIL dài nhất từ 3 thì nối cảnh báo. List rỗng → `Chưa có giao dịch`. |

## 2. Đệ quy của `compress`

- **Trường hợp cơ sở:** `statuses` rỗng, trả `[]`.
- **Ghép kết quả nhỏ hơn:** nén đệ quy `statuses[1:]`. Nếu trạng thái đầu đã chuẩn hóa giống nhóm đầu của kết quả đuôi, tạo list mới gồm tuple đầu tăng số đếm và phần nhóm còn lại. Nếu khác (hoặc đuôi rỗng), tạo list mới có nhóm `(trạng thái đầu, 1)` đứng trước đuôi.
- **Tiến về cơ sở:** mỗi lần gọi bỏ phần tử đầu bằng `statuses[1:]`, nên độ dài giảm đúng một.

### Chạy tay `compress(["OK", "ok", "FAIL"])`

| Phần được xử lý | Nén phần còn lại | Ghép trạng thái đầu |
|---|---|---|
| `[]` | — | `[]` (cơ sở) |
| `["FAIL"]` | `[]` | `[(`FAIL`, 1)]` |
| `["ok", "FAIL"]` | `[(`FAIL`, 1)]` | `[(`OK`, 1), (`FAIL`, 1)]` vì khác nhóm đầu |
| `["OK", "ok", "FAIL"]` | `[(`OK`, 1), (`FAIL`, 1)]` | `[(`OK`, 2), (`FAIL`, 1)]` vì trùng nhóm đầu |

Ở cả hai trường hợp ghép, toán tử nối tạo list mới; tuple đầu cũng được tạo mới khi tăng đếm. `compressed_tail` không bị gán phần tử hay sửa tại chỗ. Nhánh khác chỉ tạo tuple mới rồi nối với đuôi hiện có.

## 3. Thiết kế chuỗi FAIL và lịch sử dài

`longest_fail_streak` duyệt trực tiếp `statuses` bằng hai biến đếm. Cách này dùng `O(1)` bộ nhớ phụ và không phải cấp phát list nhóm; `compress` phù hợp hơn cho phần hiển thị nhóm trong `summary`.

Đệ quy tuyến tính theo từng trạng thái có độ sâu n. Với 504 trạng thái chạy dưới giới hạn mặc định; khoảng 1.100 trạng thái có thể vượt giới hạn đệ quy Python và gây `RecursionError`. Để hỗ trợ lịch sử ba năm, cần đổi `compress` sang cách chia đôi đệ quy (độ sâu `O(log n)`) rồi ghép hai kết quả, hoặc tăng giới hạn đệ quy một cách có kiểm soát. Bản hiện tại giữ đúng thiết kế “nén phần còn lại trước” của bài, nên giới hạn mặc định là rủi ro tại khoảng 1.100 dòng.

## 4. Bộ dữ liệu thử

Kết quả mong đợi được tính tay theo chuẩn hóa trạng thái và quy tắc chỉ gộp nhóm liền nhau. Kết quả chạy thật được đối chiếu bằng `python nen_trang_thai.py` và các lời gọi trong bảng.

| Đầu vào | Bẫy | Mong đợi | Chạy thật |
|---|---|---|---|
| `["ok ", " OK", "Ok"]` | Chữ thường/khoảng trắng | `[("OK", 3)]` | `[("OK", 3)]` |
| `["OK", "FAIL", "OK"]` | Chỉ gộp liên tiếp | `[("OK", 1), ("FAIL", 1), ("OK", 1)]` | `[("OK", 1), ("FAIL", 1), ("OK", 1)]` |
| `["OK", "FAIL", "fail", "FAIL ", "OK"]` | Cảnh báo ba lần | `OK x1, FAIL x3, OK x1 | Cảnh báo: 3 lần thất bại liên tiếp` | same |
| `["FAIL", "OK", "FAIL", "FAIL"]` | FAIL không liên tiếp | chuỗi dài nhất `2`, không cảnh báo | `2`, không cảnh báo |
| `[]` | Không có giao dịch | `compress` → `[]`; summary → `Chưa có giao dịch` | `[]`; `Chưa có giao dịch` |
| `300 OK + 4 FAIL + 200 OK` | Lịch sử 504 trạng thái | 3 nhóm: `OK x300, FAIL x4, OK x200`, có cảnh báo | `OK x300, FAIL x4, OK x200` và cảnh báo |

Kịch bản chính xác được in bởi chương trình gồm các kết quả nén hiển thị và FAIL dài nhất theo brief. Dòng trạng thái dài kiểm tra thêm có thể chạy riêng để tránh làm kịch bản mẫu dài dòng.

## 5. Độ phức tạp

Với n trạng thái, mỗi tầng đệ quy tạo `statuses[1:]`, tổng chi phí cắt list là `n-1 + n-2 + ... + 1 = O(n²)` thời gian và `O(n²)` bộ nhớ cấp phát tạm cộng dồn trong quá trình đệ quy. Phép nối list cũng sao chép phần đuôi ở mỗi tầng; trong trường hợp mọi trạng thái đều giống nhau, tổng số phần tử được sao chép là bậc hai, nên thời gian tổng thể vẫn `O(n²)`. Kết quả cuối cùng chiếm `O(k)` với k nhóm, còn ngăn xếp đệ quy là `O(n)`. Bộ nhớ phụ đỉnh có thể là `O(n²)` do các lát cắt và list trung gian cùng còn sống khi lời gọi lồng nhau quay về.
