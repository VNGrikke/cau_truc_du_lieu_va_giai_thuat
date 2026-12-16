"""Bảng tin thông báo khóa học của Rikkei Learn (bài thực hành về nhà, Session 08).

Thông báo mới nhất đứng đầu (head), cũ nhất đứng cuối (tail).
Chạy thử: python bang_tin.py
"""


class Node:
    def __init__(self, value, next=None):
        self.value = value          # mã thông báo, ví dụ "TB101"
        self.next = next


class NoticeBoard:
    """Danh sách liên kết đơn có head, tail và size (số thông báo đang hiện)."""

    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def to_text(self):
        parts = []
        current = self.head
        while current is not None:
            parts.append(current.value)
            current = current.next
        return " -> ".join(parts + ["None"])

    

def post(board, notice_id):
    """Đăng thông báo mới lên đầu bảng tin trong O(1)."""
    normalized_notice = notice_id.strip().upper()
    new_notice = Node(normalized_notice)
    current = board.head
    board.head = new_notice
    board.head.next = current
    board.size +=1


def latest(board, k):
    """Trả list mã của tối đa k thông báo đầu bảng tin, theo thứ tự; không làm đổi bảng tin."""

    new_notices = []
    current = board.head
    for i in range(k):
        next_notice = current.next
        new_notices.append(current.value)
        current = next_notice

    return new_notices


def pin(board, notice_id):
    """Ghim: chuyển thông báo notice_id đầu tiên lên đầu bảng tin. Có thì trả True, không có thì trả False.
    
    Thông báo đã ở đầu thì giữ nguyên và trả True. Không tạo node mới.
    """
    if board.head is None:              # bảng tin rỗng
        return False
    if board.head.value == notice_id:   # đã ở đầu
        return True

    prev = board.head                   # tìm node đứng ngay trước node cần ghim
    while prev.next is not None and prev.next.value != notice_id:
        prev = prev.next
    if prev.next is None:               # không tìm thấy
        return False

    target = prev.next
    prev.next = target.next             # 1. gỡ target khỏi vị trí cũ
    if target is board.tail:            # 2. target là đuôi -> tail lùi về prev
        board.tail = prev
    target.next = board.head            # 3. nối target vào trước head cũ
    board.head = target
    return True


def archive_old(board, keep):
    keep = max(keep, 0)                 # keep âm thì coi như 0
    if keep >= board.size:              # không có gì để cắt
        return []

    if keep == 0:                       # cắt hết
        current = board.head
        board.head = None
        board.tail = None
    else:
        last_kept = board.head          # đi tới node cuối cùng được giữ lại
        for _ in range(keep - 1):
            last_kept = last_kept.next
        current = last_kept.next        # phần bị cắt bắt đầu từ đây
        last_kept.next = None           # tách phần cắt khỏi bảng tin
        board.tail = last_kept          # tail mới là node cuối được giữ

    removed = []
    while current is not None:          # thu mã của phần đã cắt, theo thứ tự trên bảng tin
        removed.append(current.value)
        current = current.next

    board.size = keep
    return removed


# Phần B: ghi Big-O thời gian dạng "O(1)", "O(n)", "O(n²)" (hoặc "O(n^2)"), n là số thông báo trên bảng tin.
ANSWERS = {
    "post": "O(1)",
    "pin_xau_nhat": "O(n)",
    "archive_old": "O(n)",
    "list_post_dau": "O(n)",
}


if __name__ == "__main__":
    board = NoticeBoard()
    for nid in ["TB101", "TB102", "TB103", "TB104", "TB105"]:
        post(board, nid)
    print(board.to_text(), "| size:", board.size)
    print("3 tin mới nhất:", latest(board, 3))
    print("ghim TB101:", pin(board, "TB101"), "|", board.to_text())

    print("lưu trữ:", archive_old(board, 2), "|", board.to_text(), "| size:", board.size)
