# Phân tích và thiết kế: lộ trình Ahamove

## 1. Input / Output

| Hàm / chức năng | Đầu vào | Kết quả bình thường | Trường hợp biên / lỗi |
|---|---|---|---|
| `make_route()` (có sẵn) | Không có | List mới gồm 5 điểm mẫu | Mỗi lần gọi trả bản sao để lộ trình có thể sửa riêng. |
| `check_name(name)` (có sẵn) | `str` | Tên đã bỏ khoảng trắng hai đầu | Rỗng hoặc dài hơn 40 ký tự báo `Tên điểm dừng phải có từ 1 đến 40 ký tự`. |
| `insert_stop(route, pos, name)` | `route: list[str]`, vị trí 1..n+1, tên `str` | Thêm tên đã chuẩn hóa vào đúng vị trí; trả số điểm cũ phải dịch sang phải | Chèn đầu dịch n điểm; chèn cuối dịch 0; vị trí sai báo `Vị trí phải từ 1 đến n+1`; tên sai dùng lỗi của `check_name`. Sửa chính list. |
| `remove_stop(route, pos)` | `route: list[str]`, vị trí 1..n | Trả `(tên_đã_xóa, số_điểm_dịch)`; xóa tại chỗ và giữ thứ tự | Xóa đầu dịch n-1; xóa cuối dịch 0; list rỗng báo `Vị trí phải từ 1 đến 0`, vị trí sai báo `Vị trí phải từ 1 đến n`. |
| `reverse_range(route, i, j)` | List và hai chỉ số 0-based, hai đầu gồm trong đoạn | Đảo đoạn tại chỗ; trả số lần đổi cặp | Đoạn có 0 hoặc 1 phần tử trả 0; bộ nhớ phụ O(1). |
| `reverse_route(route)` | `list[str]` | Đảo toàn bộ list tại chỗ; trả số lần đổi chỗ | List rỗng hoặc một phần tử trả 0. |
| `rotate_route(route, k)` | `list[str]`, vị trí bắt đầu 1..n | Xoay để điểm thứ k lên đầu; các điểm trước đó chuyển xuống cuối, giữ nguyên thứ tự; trả tổng số lần đổi chỗ | k=1 giữ nguyên, trả 0; k=n đưa điểm cuối lên đầu; list rỗng hoặc vị trí sai báo `Vị trí phải từ 1 đến n`. Không tạo list phụ. |
| Menu | Lựa chọn và dữ liệu dạng chuỗi | Gọi đúng nghiệp vụ, in trạng thái/đếm điểm dịch | Vị trí không nguyên: `Lỗi: Vị trí phải là số nguyên`; menu con sai: `Lựa chọn không hợp lệ.`; menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`; tên trống: thêm tiền tố `Lỗi: `. |

Hàm nghiệp vụ không đọc bàn phím và không in. `main.py` nhận dữ liệu, bắt lỗi `ValueError`, in tiền tố `Lỗi: ` và quay lại menu.

## 2. Luồng chương trình

```text
route = make_route()
lặp menu chính:
    1: in lộ trình đã đánh số
    2: đọc vị trí và tên; insert_stop; in số điểm đã dịch
    3: đọc vị trí; remove_stop; in tên và số điểm đã dịch
    4: hiện menu con
       1: reverse_route; in số lần đổi chỗ
       2: đọc điểm bắt đầu; rotate_route; in số lần đổi chỗ
       khác: báo lựa chọn menu con không hợp lệ
    5: in lời chào và kết thúc
    khác: báo lựa chọn menu chính không hợp lệ
Lỗi dữ liệu: in Lỗi: <thông báo>, không thoát chương trình
```

## 3. Số điểm phải dịch khi chèn và xóa

Gọi n là số điểm trước thao tác và i là vị trí 1-based.

| Thao tác | Vị trí 1 | Vị trí giữa i | Vị trí cuối | Big-O thời gian |
|---|---:|---:|---:|---:|
| Chèn | n điểm dịch | n-i+1 điểm dịch | Vị trí n+1: 0 điểm | O(n-i+1), xấu nhất O(n) |
| Xóa | n-1 điểm dịch | n-i điểm dịch | Vị trí n: 0 điểm | O(n-i), xấu nhất O(n) |

Khi chèn, hàm thêm một ô cuối rồi đi từ cuối về trái. Nếu đi từ trái sang phải, phần tử chưa dịch sẽ bị ghi đè. Khi xóa, hàm đi từ vị trí xóa về phải theo hướng trái sang phải, chép phần tử kế tiếp vào ô trống; sau cùng bỏ ô cuối bằng `pop()` không tham số. Cả hai sửa list hiện tại, dùng O(1) bộ nhớ phụ.

## 4. Xoay bằng ba lần đảo đoạn

Với 5 điểm mẫu và k=3, chia list thành `A = [Kho Quận 1, Chợ Bến Thành]` và `B = [Nhà thờ Đức Bà, Landmark 81, Thảo Điền]`. Đảo A, đảo B, rồi đảo cả list sẽ biến `A+B` thành `B+A`, tức bắt đầu từ điểm thứ 3 mà thứ tự hai đoạn được bảo toàn.

| Bước | Lộ trình sau bước |
|---|---|
| Ban đầu | Kho Quận 1, Chợ Bến Thành, Nhà thờ Đức Bà, Landmark 81, Thảo Điền |
| Đảo đoạn đầu (0..1) | Chợ Bến Thành, Kho Quận 1, Nhà thờ Đức Bà, Landmark 81, Thảo Điền |
| Đảo đoạn sau (2..4) | Chợ Bến Thành, Kho Quận 1, Thảo Điền, Landmark 81, Nhà thờ Đức Bà |
| Đảo cả list (0..4) | Nhà thờ Đức Bà, Landmark 81, Thảo Điền, Kho Quận 1, Chợ Bến Thành |

Nếu đoạn dài m, đảo đoạn đó đổi chỗ `floor(m/2)` cặp. Với p=k-1, số lần đổi chỗ tổng là `floor(p/2) + floor((n-p)/2) + floor(n/2)`; trường hợp k=1 được trả về ngay với 0 lần. Với n=5, k=3: 1+1+2=4 lần đổi chỗ. Xoay dùng O(1) bộ nhớ phụ; cách cắt lát/ghép thường tạo ít nhất một list mới O(n), không đáp ứng yêu cầu tại chỗ.

Xoay 200.000 điểm trong test hoàn tất dưới giới hạn 2 giây. `reverse_range` chỉ dùng hai chỉ số đầu/cuối và hoán đổi tại chỗ, không dùng cắt lát, `reverse`, `reversed` hay tạo list mới.
