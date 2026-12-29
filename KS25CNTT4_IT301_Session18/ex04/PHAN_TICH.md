# Phân tích và thiết kế Vietjet Boarding CLI

Nguồn khởi đầu là [bài 04](https://github.com/cuongtm191221/it301-bai-tap-ve-nha/tree/main/session-16-thuc-hanh-cli/bai-04). Giữ nguyên `GROUPS`, `make_passengers`, `show_menu` và tệp `kiem_tra.py`.

## 1. Input / Output

| Chức năng | Input | Output và thay đổi | Trường hợp biên |
|---|---|---|---|
| Xem thứ tự | Chọn 1 | In danh sách đánh số theo thứ tự lên máy bay, giữ nguyên danh sách check-in | Danh sách rỗng in `Không còn khách chờ` |
| Check-in | Chọn 2, mã vé, nhóm, ghế | Chuẩn hóa và thêm cuối danh sách, in `Đã check-in <mã>` | Mã sai, mã trùng, nhóm sai, ghế sai hoặc ghế trùng đều báo lỗi. Dữ liệu khác hoa thường được nhận và chuẩn hóa. |
| Mời khách | Chọn 3, số khách k | In `Mời lên máy bay: <mã>, <mã>`, xóa k khách đầu theo thứ tự lên máy bay khỏi danh sách chờ | k bằng 0, lớn hơn số khách, chữ hoặc số không nguyên đều báo lỗi. Mời hết thì danh sách rỗng. |
| Thoát | Chọn 4 | In số khách còn chờ và `Tạm biệt!` | Menu sai báo lựa chọn không hợp lệ và hỏi lại. |

Lỗi nghiệp vụ được in sau `Lỗi: `.

- Mã vé sai báo `Mã vé phải có dạng VJ và 4 chữ số`.
- Mã trùng báo `Hành khách đã check-in: <mã>`.
- Nhóm sai báo `Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường`.
- Ghế sai báo `Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F`.
- Ghế trùng báo `Ghế <ghế> đã có người`.
- k sai báo `Số khách phải từ 1 đến <n>`, với n là số khách đang chờ.

Mã và ghế được bỏ khoảng trắng, viết hoa. Tên nhóm được đối chiếu không phân biệt hoa thường và lưu theo tên chuẩn. Ghế có số 0 đứng trước được chuẩn hóa về số hàng, nên 01A và 1A được xem là cùng ghế.

## 2. Luồng chương trình

1. Tạo danh sách khách theo thứ tự check-in và in menu.
2. Đọc lựa chọn. Với lựa chọn 1, tạo bản sao đã xếp và in từng khách.
3. Với lựa chọn 2, đọc mã, nhóm, ghế. Kiểm tra định dạng và trùng trước khi thêm.
4. Với lựa chọn 3, đọc k và kiểm tra giới hạn. Xếp bản sao, lấy k mã đầu, xóa các khách đó khỏi danh sách chờ và in mã.
5. Với lựa chọn 4, in số khách chờ và kết thúc. Với lựa chọn khác, in thông báo và quay lại menu.
6. Bắt `ValueError` ở menu để báo lỗi rồi tiếp tục. Khi hết dữ liệu nhập hoặc người dùng ngắt, in lời chào và kết thúc.

Danh sách lưu trong bộ nhớ của phiên chạy. Kiểm tra trùng áp dụng cho khách còn trong danh sách chờ. Sau khi mời, khách được xóa theo yêu cầu của bài.

## 3. Khóa so sánh ba tiêu chí

Hàm `_boarding_key` trả bộ `(hạng nhóm, -hàng, chữ ghế)`.

- Hỗ trợ đặc biệt có hạng 0, SkyBoss 1, Thường 2.
- Hàng được đổi dấu để hàng lớn có khóa nhỏ hơn. Ví dụ 31A có khóa hàng -31, đứng trước hàng -12.
- Khi cùng nhóm và hàng, chữ A đứng trước F theo thứ tự chữ cái.

Python so sánh các thành phần của bộ lần lượt. Ví dụ `(2, -31, "A")` đứng trước `(2, -31, "F")`.

## 4. Insertion sort

1. Sao chép list ngoài bằng `passengers.copy()`.
2. Duyệt từ phần tử thứ hai, lưu khách hiện tại và khóa của họ.
3. Đi lùi qua đoạn đã xếp. Nếu khóa khách trước lớn hơn khóa hiện tại, dịch khách trước sang phải.
4. Chèn khách hiện tại vào vị trí trống. Lặp đến hết list.

So sánh bằng dấu `>` giúp giữ thứ tự ban đầu khi cả ba khóa bằng nhau. Việc chỉ đổi vị trí trong bản sao không sửa danh sách check-in. Thời gian tốt nhất O(n), xấu nhất O(n²); list kết quả dùng O(n) bộ nhớ.

```mermaid
flowchart TD
    A[Bắt đầu] --> B[Sao chép danh sách]
    B --> C{Còn khách cần chèn?}
    C -- Không --> H[Trả danh sách mới]
    C -- Có --> D[Lưu khách và khóa hiện tại]
    D --> E{Còn khách trước có khóa lớn hơn?}
    E -- Có --> F[Dịch khách trước sang phải và lùi chỉ số]
    F --> E
    E -- Không --> G[Chèn khách hiện tại và tăng chỉ số]
    G --> C
```

### Chạy tay trên 6 khách mẫu

Ký hiệu số 1 đến 6 tương ứng với mã VJ1001 đến VJ1006.

| Bước | Khách chèn | Khách bị dịch sang phải | List sau bước |
|---|---|---|---|
| Ban đầu | — | — | 1 2 3 4 5 6 |
| i = 1 | 2 | 1 | 2 1 3 4 5 6 |
| i = 2 | 3 | 1 | 2 3 1 4 5 6 |
| i = 3 | 4 | 1, 3, 2 | 4 2 3 1 5 6 |
| i = 4 | 5 | 1, 3 | 4 2 5 3 1 6 |
| i = 5 | 6 | 1, 3, 5 | 4 2 6 5 3 1 |

Kết quả lần lượt là VJ1004, VJ1002, VJ1006, VJ1005, VJ1003, VJ1001. Hai khách Thường ở hàng 31 được xếp 31A trước 31F.

## 5. Kiểm chứng

Chạy `python kiem_tra.py` cho kết quả **4/4 mục đạt**. Bộ kiểm tra giữ nguyên gồm kiểm tra ghế, nhóm và check-in, thứ tự trên bản sao, mời khách và kịch bản CLI có dữ liệu sai. Có thể chạy chương trình bằng `python main.py`.

Kiểm tra bổ sung 410 danh sách ngẫu nhiên với seed 1604 xác nhận thứ tự ba khóa, danh sách gốc không đổi khi xem và việc xóa đúng khách khi mời. Các ca biên ghế trùng, mã trùng, mã sai, nhóm sai và mời khi danh sách rỗng cũng đạt.
