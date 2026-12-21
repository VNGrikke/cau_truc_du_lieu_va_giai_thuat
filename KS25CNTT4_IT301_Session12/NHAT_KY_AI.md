# NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION

## 1. Các cuộc trò chuyện với AI (Phần 2)

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
|---|---|---|---|
| 1 | ChatGPT / Codex | [Điền link chia sẻ cuộc trò chuyện nếu có] | Rà soát ai_thong_ke.py, chạy kiểm thử và đo hiệu năng, hoàn thiện PHAN_TICH.md và NHAT_KY_AI.md. |

## 2. Giữ – sửa – loại bỏ (ai_thong_ke.py)

| Hàm | Quyết định (giữ / sửa / loại bỏ) | Dữ liệu thử chứng minh | Lý do |
|---|---|---|---|
| ai_tong_kwh | Giữ | Ba phiên 10, 20, 5 kWh cho kết quả 35; danh sách rỗng cho 0 theo vòng lặp. | Cộng mỗi phiên một lần, O(n), không sửa dữ liệu đầu vào. |
| ai_bo_phien_xong | Sửa | Hai phiên xong liên tiếp có 10 và 20 kWh, tiếp theo là phiên đang sạc 5 kWh. Hàm gốc còn trả phiên 20 kWh và làm đổi danh sách đầu vào. Bản bo_phien_xong chỉ trả phiên 5 kWh và giữ nguyên đầu vào. | Dùng list comprehension để tạo danh sách mới, giữ thứ tự, O(n). |
| ai_dem_luot | Giữ | Với ['A', 'B', 'A', 'C', 'B'] nhận [('A', 2), ('B', 2), ('C', 1)]. | Đúng thứ tự và số lượt trong phép thử. Chi phí O(n²) có thể cao khi dữ liệu lớn; có thể thay bằng dict đếm theo thứ tự chèn nếu cần tối ưu. |

## 3. Mã AI viết cho bạn ở Phần 2: một chỗ AI viết sai hoặc chưa đủ và cách bạn phát hiện

Hàm ai_bo_phien_xong duyệt ds_phien rồi gọi ds_phien.remove(phien) khi trạng thái là xong. Mình thử danh sách có hai phiên xong liên tiếp (10 và 20 kWh), sau đó là một phiên đang sạc (5 kWh). Kết quả gốc còn phiên 20 kWh đã xong và danh sách ban đầu bị thay đổi. Nguyên nhân là khi xóa phần tử, phần tử kế tiếp dịch vào vị trí vừa xóa và bị vòng lặp bỏ qua. Bản bo_phien_xong ở cuối ai_thong_ke.py dùng list comprehension để tạo danh sách mới. Khi chạy lại, chỉ phiên 5 kWh được trả về và danh sách đầu vào vẫn có đủ ba phiên.

Đã chạy python -m pytest -q trong thư mục voltgo_station. Kết quả 17 kiểm thử đạt, có một cảnh báo về phiên bản pytest của thư viện anyio.
