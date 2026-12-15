"""Hàng chờ phát nhạc: danh sách liên kết đơn, mỗi node giữ một chuỗi "MÃ_BÀI - TÊN_BÀI"."""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class PlayQueue:
    def __init__(self):
        self.head = None    # bài sẽ phát tiếp theo
        self.tail = None    # bài cuối hàng chờ
        self.size = 0       # số bài đang chờ
        self._codes = set() # chỉ mục mã để phát hiện trùng trung bình O(1)

    def add_song(self, code, title):
        """Thêm một bài vào cuối hàng chờ. Trả về thông báo (xem đề, mục 2.1)."""
        normalized_code = code.strip().upper()
        normalized_title = title.strip()
        if normalized_code in self._codes:
            return f"Bài {normalized_code} đã có trong hàng chờ."

        song = f"{normalized_code} - {normalized_title}"
        new_node = Node(song)
        if self.tail is None:
            self.head = new_node
            self.tail = new_node
        else:
            # Nối node mới sau tail hiện tại rồi cập nhật tail trong O(1).
            self.tail.next = new_node
            self.tail = new_node
        self._codes.add(normalized_code)
        self.size += 1
        return f"Đã thêm: {song}"

    def play_next(self):
        """Lấy bài ở đầu hàng chờ ra để phát. Trả về thông báo (xem đề, mục 2.2)."""
        if self.head is None:
            return "Hàng chờ đang trống, không có bài để phát."

        current_node = self.head
        self.head = current_node.next
        self.size -= 1
        if self.head is None:
            # Sau khi lấy node cuối, cả head và tail đều phải được xóa.
            self.tail = None
        current_node.next = None
        code = current_node.value.split(" - ", 1)[0]
        self._codes.remove(code)
        return f"Đang phát: {current_node.value}"

    def remove_song(self, code):
        """Bỏ bài có mã code khỏi hàng chờ. Trả về thông báo (xem đề, mục 2.3)."""
        normalized_code = code.strip().upper()
        previous_node = None
        current_node = self.head

        while current_node is not None:
            current_code = current_node.value.split(" - ", 1)[0]
            if current_code == normalized_code:
                if previous_node is None:
                    self.head = current_node.next
                else:
                    # Bỏ node bằng cách nối node trước sang node kế tiếp.
                    previous_node.next = current_node.next

                if self.tail is current_node:
                    # Nếu bỏ node cuối, tail lùi về node đứng trước nó.
                    self.tail = previous_node
                self.size -= 1
                self._codes.remove(normalized_code)
                current_node.next = None
                return f"Đã bỏ: {current_node.value}"

            previous_node = current_node
            current_node = current_node.next

        return f"Không tìm thấy bài {normalized_code} trong hàng chờ."

    def to_lines(self):
        """Trả về list các dòng hiển thị hàng chờ (xem đề, mục 2.4)."""
        if self.head is None:
            return ["Hàng chờ đang trống."]

        lines = []
        current_node = self.head
        position = 1
        while current_node is not None:
            lines.append(f"{position}. {current_node.value}")
            current_node = current_node.next
            position += 1
        return lines


if __name__ == "__main__":
    queue = PlayQueue()
    print(queue.add_song("ZM001", "Bình minh trên phố"))
    print(queue.add_song("  zm002 ", " Mưa đêm "))
    print(queue.add_song("ZM003", "Đường về nhà"))
    print(queue.add_song("zm001", "Bình minh trên phố"))
    print(queue.remove_song("ZM999"))
    print(queue.remove_song("zm003"))
    print(queue.add_song("ZM004", "Phố cũ"))
    for line in queue.to_lines():
        print(line)
    print("Số bài đang chờ:", queue.size)
    print(queue.play_next())
    print(queue.play_next())
    print(queue.play_next())
    print(queue.play_next())
    for line in queue.to_lines():
        print(line)

