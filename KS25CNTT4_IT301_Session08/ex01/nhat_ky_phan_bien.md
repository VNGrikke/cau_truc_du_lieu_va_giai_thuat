# Nhật ký phản biện Phần C

Họ tên và mã sinh viên chưa điền.

| Hàm | Trường hợp biên và test | Bản AI | Quyết định và lý do | Sau sửa |
|---|---|---|---|---|
| `remove_all` | `test_em_remove_all_adjacent`, `test_em_remove_all_tail`, `test_em_remove_all_empty_and_all_match` | Test liền nhau trả 1 thay vì 2. Test xóa đuôi gặp `AttributeError`. Test rỗng và xóa hết đạt. | Sửa. Sau khi xóa, giữ `prev` để xét node kế tiếp mới. Chỉ tiến `prev` khi không xóa. Cuối vòng lặp đặt `tail` bằng `prev`. | Các test đạt, có kiểm tra `tail` và `size`. |
| `count_with_prefix` | `test_em_count_with_prefix_boundaries` | Đạt với tiền tố ở đầu, cuối, không khớp, tiền tố rỗng và bảng rỗng. | Giữ. Hàm duyệt hết các node, tăng đếm khi `startswith` đúng và không sửa bảng. | Đạt. |
| `oldest` | `test_em_oldest_empty`, `test_em_oldest_single_and_after_remove` | Bảng rỗng gây `AttributeError`. Sau xóa đuôi, `remove_all` của AI cũng gây lỗi. | Sửa. Kiểm tra `tail is None` trước khi đọc `value`. Giữ cách truy cập `tail` trong O(1). | Đạt với bảng rỗng, một node và sau xóa đuôi. |

Trước khi sửa, `python -m pytest -q test_ai_bang_tin.py` cho **4 failed, 6 passed**. Sau khi sửa, cùng lệnh cho **10 passed**. Máy có một cảnh báo tương thích từ plugin pytest của AnyIO.

Bốn test gốc chưa thử hai node khớp liên tiếp ở giữa, xóa đuôi và đọc `oldest` trên bảng rỗng. Vì vậy cả bốn test có thể đạt dù mã vẫn lỗi.

## Việc dùng AI

- Câu lệnh gửi trong cuộc trao đổi có kèm đề bài “bo qua phan AI-0 hay lam phan nay cho toi”.
- Không đồng ý với nhận định ba hàm đã đúng chỉ vì test gốc đạt. Các test `test_em_remove_all_adjacent`, `test_em_remove_all_tail` và `test_em_oldest_empty` chứng minh lỗi cụ thể. Hàm đếm tiền tố được giữ vì các trường hợp đã kiểm tra đều đạt.
