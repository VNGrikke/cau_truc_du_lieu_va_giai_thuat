"""Phát hiện yêu cầu đặt xe bị gửi lặp trên ứng dụng Xanh SM."""


def normalize(request):
    """Có sẵn. Yêu cầu chuẩn: bỏ khoảng trắng hai đầu, chữ in hoa."""
    return request.strip().upper()


def first_repeat_v1(requests):
    """Giải pháp 1: cặp (vị trí lần đầu, vị trí lặp) của yêu cầu lặp sớm nhất (vị trí đếm từ 1), không có thì None."""
    # Duyệt từng yêu cầu và so với các yêu cầu đứng trước.
    # Thời gian O(n²), bộ nhớ phụ O(1) nếu độ dài chuỗi bị chặn.
    for repeat_index, request in enumerate(requests):
        current = normalize(request)
        for first_index in range(repeat_index):
            if normalize(requests[first_index]) == current:
                return first_index + 1, repeat_index + 1
    return None


def first_repeat_v2(requests):
    """Giải pháp 2: cùng kết quả với giải pháp 1."""
    # Lưu vị trí đầu tiên của mỗi chuỗi chuẩn hóa trong bảng băm.
    # Thời gian trung bình O(n), bộ nhớ phụ O(n) với chuỗi dài có giới hạn.
    first_positions = {}
    for position, request in enumerate(requests, start=1):
        current = normalize(request)
        if current in first_positions:
            return first_positions[current], position
        first_positions[current] = position
    return None


def repeat_message(requests):
    """Dòng thông báo cho nhóm hỗ trợ."""
    # Dùng bảng băm để tìm lặp rồi định dạng yêu cầu đã chuẩn hóa.
    # Thời gian trung bình O(n), bộ nhớ phụ O(n) với chuỗi dài có giới hạn.
    result = first_repeat_v2(requests)
    if result is None:
        return f"Không có yêu cầu lặp trong {len(requests)} yêu cầu."
    first_position, repeat_position = result
    request = normalize(requests[repeat_position - 1])
    return f"Yêu cầu thứ {repeat_position} ({request}) lặp lại yêu cầu thứ {first_position}."


if __name__ == "__main__":
    requests = ["KH001>NOIBAI", "KH002>HOANKIEM", "KH003>MYDINH", "kh002>hoankiem ", "KH001>NOIBAI"]
    print(first_repeat_v1(requests), first_repeat_v2(requests))
    print(repeat_message(requests))
    print(repeat_message(["KH001>NOIBAI", "KH001>MYDINH", "KH002>NOIBAI"]))
    print(repeat_message([]))
    big = ["KH%06d>Q1" % i for i in range(200000)] + ["kh000123>q1"]
    print(repeat_message(big))
