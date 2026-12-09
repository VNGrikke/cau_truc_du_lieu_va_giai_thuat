"""Nén lịch sử trạng thái nạp tiền tự động."""


def clean(status):
    """Chuẩn hóa trạng thái cũ về dạng chữ hoa, không có khoảng trắng thừa."""
    return status.strip().upper()


def compress(statuses):
    """Gộp các trạng thái giống nhau liền nhau thành (trạng thái, số lần)."""
    if not statuses:
        # Trường hợp cơ sở: lịch sử rỗng không có nhóm nào.
        return []

    cleaned_head = clean(statuses[0])
    compressed_tail = compress(statuses[1:])

    # Ghép: tạo list mới; nhóm ở tầng dưới không bị sửa tại chỗ.
    if compressed_tail and compressed_tail[0][0] == cleaned_head:
        first_status, first_count = compressed_tail[0]
        return [(first_status, first_count + 1)] + compressed_tail[1:]

    # Trạng thái đầu khác nhóm kế tiếp hoặc phần đuôi rỗng: thêm nhóm mới.
    return [(cleaned_head, 1)] + compressed_tail


def longest_fail_streak(statuses):
    """Trả về số lần FAIL liên tiếp dài nhất."""
    longest = 0
    current = 0
    for status in statuses:
        if clean(status) == "FAIL":
            current += 1
            if current > longest:
                longest = current
        else:
            current = 0
    return longest


def summary(statuses):
    """Tạo dòng tóm tắt và cảnh báo khi có ít nhất ba FAIL liền nhau."""
    groups = compress(statuses)
    if not groups:
        return "Chưa có giao dịch"

    result = ", ".join(status + " x" + str(count) for status, count in groups)
    if longest_fail_streak(statuses) >= 3:
        result += " | Cảnh báo: 3 lần thất bại liên tiếp"
    return result


if __name__ == "__main__":
    print(summary(["OK", "OK", "FAIL", "OK"]))
    print(summary(["ok ", " OK", "Ok"]))
    print(summary(["OK", "FAIL", "fail", "FAIL ", "OK", "FAIL"]))
    print(summary([" pending "]))
    print(summary([]))
    print("FAIL dài nhất:", longest_fail_streak(["FAIL", "OK", "FAIL", "FAIL"]))
