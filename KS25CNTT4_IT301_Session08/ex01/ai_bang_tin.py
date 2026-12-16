"""Ba hàm tiện ích cho bảng tin, do trợ lý AI viết (Phần C, Mức AI: AI-2).

AI nhắn kèm: "Đã viết xong ba hàm, chạy test_ai_bang_tin.py đều xanh."
"""
from bang_tin import NoticeBoard


def remove_all(board, notice_id):
    """Xóa mọi thông báo có mã notice_id. Trả số thông báo đã xóa; cập nhật head, tail, size."""
    removed = 0
    while board.head is not None and board.head.value == notice_id:
        board.head = board.head.next
        board.size -= 1
        removed += 1
    if board.head is None:
        board.tail = None
        return removed
    prev = board.head
    while prev.next is not None:
        if prev.next.value == notice_id:
            prev.next = prev.next.next
            board.size -= 1
            removed += 1
        else:
            # Giữ prev tại chỗ sau khi xóa để kiểm tra node kế tiếp mới.
            prev = prev.next
    board.tail = prev
    return removed


def count_with_prefix(board, prefix):
    """Đếm số thông báo có mã bắt đầu bằng prefix (ví dụ "KT" cho thông báo kiểm tra)."""
    total = 0
    current = board.head
    while current is not None:
        if current.value.startswith(prefix):
            total += 1
        current = current.next
    return total


def oldest(board):
    """Trả mã thông báo cũ nhất (ở tail) trong O(1); bảng tin rỗng thì trả None."""
    return None if board.tail is None else board.tail.value


if __name__ == "__main__":
    print(NoticeBoard().to_text())
