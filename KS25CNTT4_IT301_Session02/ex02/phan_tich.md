# Phân tích và thiết kế: Fahasa Stock CLI

Mỗi bản ghi sách có dạng `[mã sách, tên sách, số cuốn tồn, giá bán (đồng)]`.

## 1. Input / Output

| Chức năng | Input | Output thường | Bẫy và cách xử lý |
|---|---|---|---|
| 1. Xem kho sách | Không có; dùng kho hiện tại | In mỗi đầu sách một dòng có số thứ tự; sau đó in `Tổng: <a> đầu sách, <b> cuốn, trị giá <c>`; trị giá được định dạng dấu chấm và `đ` | Kho rỗng in `Kho sách đang trống.` |
| 2. Nhập sách | Mã sách; nếu đã có thì nhập số lượng thêm. Nếu là mã mới thì nhập tên, giá bán, số lượng | Mã có sẵn: báo tên và tồn hiện tại, cộng số lượng, in tồn mới. Mã mới: thêm bản ghi ở cuối kho và báo mã cùng số đầu sách mới | Mã mới trống: `Lỗi: Mã sách không được để trống`; mã mới trùng: `Lỗi: Mã sách <MÃ> đã có trong kho`; tên trống: `Lỗi: Tên sách không được để trống`; số lượng sai: `Lỗi: Số lượng phải là số nguyên dương`; giá sai: `Lỗi: Giá bán phải là số nguyên dương`. Dữ liệu sai không làm thay đổi kho |
| 3. Bán sách | Mã sách, số lượng bán | Trừ tồn và in số cuốn còn lại; bán hết hợp lệ, tồn còn 0 | Mã không có: `Lỗi: Mã sách <MÃ> không có trong kho`; số lượng sai báo lỗi số nguyên dương; bán nhiều hơn tồn: `Lỗi: Không đủ sách: còn <n> cuốn`, tồn giữ nguyên |
| 4. Top 3 sách tồn nhiều nhất | Không có; dùng kho hiện tại | In tối đa ba sách theo số tồn giảm dần; nếu bằng tồn thì theo thứ tự ban đầu trong kho | Kho rỗng in `Kho sách đang trống.`. Không sắp xếp trực tiếp danh sách kho, vì việc đó sẽ đổi thứ tự dữ liệu gốc. Sắp xếp bản sao nên kho vẫn giữ nguyên |
| 5. Thoát | Chọn `5` | In `Đã đóng sổ kho. Hẹn gặp lại!` rồi kết thúc | — |
| Menu | Chuỗi lựa chọn | Chọn `1`–`5` để gọi chức năng tương ứng | `abc`, `7`, `2.5` hoặc Enter: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và hỏi lại |

Mã sách được cắt khoảng trắng hai đầu và đổi thành chữ in hoa. Giá bán và số lượng phải là số nguyên dương; `0`, số âm, số thập phân, chữ hoặc chuỗi rỗng đều không hợp lệ. Các kiểm tra xảy ra trước khi sửa kho để lỗi không làm dữ liệu dở dang.

## 2. Luồng chương trình

1. Gọi `make_books()` để lấy bản sao kho mẫu.
2. Lặp in menu và đọc lựa chọn; nếu không đúng một trong các chuỗi `1`, `2`, `3`, `4`, `5`, báo lỗi rồi lặp tiếp.
3. Xem kho: duyệt từng sách để in, đồng thời tính số đầu sách, số cuốn và tổng giá trị tồn (`số cuốn × giá bán`).
4. Nhập sách: tìm mã sau khi chuẩn hóa. Nếu đã có, hỏi số lượng và cộng dồn sau khi xác thực. Nếu chưa có, hỏi tên, giá, số lượng; chỉ thêm bản ghi sau khi mọi trường hợp lệ.
5. Bán sách: tìm mã, kiểm tra số lượng dương và tồn đủ trước khi trừ; lỗi được bắt tại menu chức năng, chương trình tiếp tục chạy.
6. Top 3: kho rỗng thì báo kho trống; nếu có sách, tạo bản sao có thứ tự theo tồn giảm dần rồi in tối đa ba phần tử đầu. Danh sách kho ban đầu không đổi.
7. Chọn 5 thì in lời chào và dừng.

## 3. Top 3 và bộ nhớ phụ

Không sắp xếp trực tiếp `books` vì thao tác đó sẽ thay đổi thứ tự kho mà nhân viên đã nhập và ảnh hưởng các lần xem kho sau. `top_stock` dùng `sorted(books, key=...)`, tức tạo danh sách phụ gồm n tham chiếu đến các bản ghi. Python sắp xếp ổn định nên các sách có tồn bằng nhau giữ nguyên thứ tự tương đối. Bộ nhớ phụ tăng **O(n)**.

## 4. Big-O thời gian

Gọi n là số đầu sách trong kho.

| Chức năng | Big-O thời gian | Giải thích |
|---|---|---|
| 1. Xem kho và tính tổng | O(n) | Duyệt tất cả đầu sách một lần |
| 2. Nhập sách | O(n) | Tìm mã hiện có hoặc kiểm tra trùng mã cần tối đa n phép so sánh; cộng dồn/thêm cuối là O(1) trung bình sau khi tìm |
| 3. Bán sách | O(n) | Tìm mã tuần tự; kiểm tra và trừ tồn là O(1) |
| 4. Top 3 | O(n log n) | Sắp xếp bản sao gồm n sách; việc lấy ba phần tử đầu là O(1) |
