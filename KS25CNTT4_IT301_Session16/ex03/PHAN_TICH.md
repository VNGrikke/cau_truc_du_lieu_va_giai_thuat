# Phân tích và thiết kế An Khang Prescription CLI

## 1. Input và Output

Các hàm nghiệp vụ nhận tham số và trả kết quả hoặc phát sinh `ValueError`. Chỉ `main.py` đọc và in dữ liệu.


| Chức năng                 | Input                                                   | Kết quả                                                                |
| --------------------------- | ------------------------------------------------------- | ------------------------------------------------------------------------ |
| Tạo đơn                  | Số điện thoại, chuỗi thuốc như`PARA x2, VITC x1` | Trả mã đơn, CLI in`Đã tạo đơn DT0004.`                          |
| Tra danh sách              | Số điện thoại, chọn 1                              | Danh sách mã theo thứ tự tạo, CLI in`Các đơn: ...`               |
| Tra thuốc mua nhiều nhất | Số điện thoại, chọn 2                              | Cặp mã thuốc và tổng số lượng, CLI in Mua nhiều nhất: VITC (4) |
| Hủy đơn                  | Mã đơn                                               | Trả số điện thoại, CLI in`Đã hủy đơn của khách 0912345678.`  |
| Thoát                      | Chọn 4                                                 | In số đơn còn lưu và kết thúc                                    |

Số điện thoại bỏ mọi khoảng trắng, phải gồm 10 chữ số 0–9 và bắt đầu bằng 0. Mã thuốc gồm 2–8 chữ cái Latin hoặc chữ số, không phân biệt hoa thường. Dấu x hoặc X đứng trước số lượng từ 1 đến 10. Các phần được ngăn bằng dấu phẩy.


| Trường hợp                                                   | Kết quả                                                        |
| --------------------------------------------------------------- | ---------------------------------------------------------------- |
| Số điện thoại sai                                           | `Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0`   |
| Thiếu x, số lượng ngoài khoảng, mã sai hoặc phần rỗng | `Dòng thuốc sai dạng: <phần sai>`                            |
| Thuốc trùng sau khi viết hoa                                 | `Thuốc lặp trong đơn: <MÃ>`                                 |
| Khách chưa có đơn hoặc đã hủy hết                     | `Khách <số> chưa có đơn`                                   |
| Mã đơn không tồn tại hoặc đã hủy                      | `Không có đơn <MÃ>`                                         |
| Menu chính sai                                                 | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |
| Menu phụ sai                                                   | `Lựa chọn không hợp lệ.`                                    |

CLI thêm tiền tố `Lỗi: ` cho các lỗi nghiệp vụ và tiếp tục vòng lặp. Khi tạo đơn lỗi, hai dict và bộ đếm giữ nguyên. Mã hủy được bỏ khoảng trắng ở hai đầu và chuyển sang chữ hoa.

## 2. Luồng chương trình

1. Tạo sổ mẫu bằng `make_book()`, in menu và đọc lựa chọn.
2. Tạo đơn: chuẩn hóa và kiểm tra điện thoại. Tách chuỗi theo dấu phẩy, bỏ khoảng trắng hai đầu từng phần, kiểm tra dạng và số lượng. Dùng set phát hiện mã trùng. Khi tất cả hợp lệ, cấp mã, tăng bộ đếm, lưu đơn và thêm mã vào danh sách của khách bằng `setdefault`.
3. Tra cứu: đọc số điện thoại và menu phụ. Với lựa chọn 1 hoặc 2, chuẩn hóa số và tra `by_phone`. Nếu không có khách, báo lỗi. Lựa chọn 1 trả bản sao danh sách mã. Lựa chọn 2 duyệt các đơn của khách, cộng số lượng theo mã thuốc rồi chọn tổng lớn nhất. Dict giữ thứ tự xuất hiện nên khi bằng nhau chọn thuốc gặp trước.
4. Hủy: chuẩn hóa mã, tra `orders`, xóa mã khỏi danh sách khách và xóa đơn. Nếu danh sách rỗng, xóa khóa khách. Mã đã cấp không được tái sử dụng.
5. Bắt `ValueError` tại menu, in lỗi và quay lại bước 1. Lựa chọn 4 hoặc hết đầu vào kết thúc chương trình.

## 3. Hai dict sau từng thao tác

Ký hiệu A = `0912345678`, B = `0987654321`. Các trạng thái dưới đây thể hiện đầy đủ hai dict; bảng tiếp theo chỉ trạng thái sau mỗi lượt. Trường `next` nằm ngoài hai dict.

### S0 — Sổ mẫu

```text
orders = {
  DT0001: {phone: A, items: [(PARA, 2), (VITC, 1)]},
  DT0002: {phone: B, items: [(AMOX, 1)]},
  DT0003: {phone: A, items: [(VITC, 3)]}
}
by_phone = {A: [DT0001, DT0003], B: [DT0002]}
next = 4
```

### S1 — Tạo DT0004 thành công

```text
orders = {
  DT0001: {phone: A, items: [(PARA, 2), (VITC, 1)]},
  DT0002: {phone: B, items: [(AMOX, 1)]},
  DT0003: {phone: A, items: [(VITC, 3)]},
  DT0004: {phone: B, items: [(AMOX, 2)]}
}
by_phone = {A: [DT0001, DT0003], B: [DT0002, DT0004]}
next = 5
```

### S2 — Hủy DT0001

```text
orders = {
  DT0002: {phone: B, items: [(AMOX, 1)]},
  DT0003: {phone: A, items: [(VITC, 3)]},
  DT0004: {phone: B, items: [(AMOX, 2)]}
}
by_phone = {A: [DT0003], B: [DT0002, DT0004]}
next = 5
```


| Thao tác theo màn hình mẫu và kịch bản kiểm tra    | Trạng thái sau thao tác |
| ---------------------------------------------------------- | -------------------------- |
| Khởi tạo                                                 | S0                         |
| Tra A, chọn danh sách                                    | S0                         |
| Tra A, chọn thuốc nhiều nhất, VITC (4)                 | S0                         |
| Tạo cho B với PARA x1, VITC x2, para x3, bị trùng PARA | S0                         |
| Tạo cho B với AMOX 2, sai dạng                          | S0                         |
| Tạo cho B với AMOX x2                                    | S1                         |
| Tra 0900000000, chọn danh sách, chưa có đơn          | S1                         |
| Tra A, chọn 3, sai menu phụ                              | S1                         |
| Hủy dt0001                                                | S2                         |
| Hủy DT0009, không tồn tại                              | S2                         |
| Tra A, danh sách DT0003                                   | S2                         |
| Chọn 5, sai menu chính                                   | S2                         |
| Chọn 4, thoát với 3 đơn                               | S2                         |

Nếu tiếp tục hủy DT0003 từ S2, khóa A bị xóa khỏi `by_phone`. Tra A báo chưa có đơn; hủy lại DT0003 báo không có đơn.

## 4. Cấp mã và độ phức tạp

Chỉ cấp mã sau khi dữ liệu hợp lệ để lỗi không tiêu thụ mã và không làm thay đổi sổ. Hủy đơn không giảm `next` để tránh tái sử dụng mã.

Gọi N là tổng số đơn, k là số đơn của khách, m là tổng số dòng thuốc trong các đơn của khách. Tra khóa dict có thời gian trung bình O(1). `orders_of` sao chép k mã nên tổng thời gian O(k), bộ nhớ O(k). Duyệt list toàn chuỗi cần O(N) mỗi lần tra. Tìm thuốc nhiều nhất cần O(k + m) thời gian trung bình và bộ nhớ cho các mã thuốc khác nhau. Hủy cần O(k) để xóa mã trong danh sách khách, còn tra và xóa khóa dict trung bình O(1).
