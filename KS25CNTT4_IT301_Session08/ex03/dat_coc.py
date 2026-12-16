"""Danh sách đặt cọc CellphoneS dùng danh sách liên kết đơn."""

PAGE_SIZE = 3


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class PreorderList:
    """Danh sách liên kết đơn có head, tail."""

    def __init__(self):
        self.head = None
        self.tail = None

    def to_text(self):
        """Có sẵn. Chuỗi dạng "A -> B -> None"."""
        parts = []
        current = self.head
        while current is not None:
            parts.append(str(current.value))
            current = current.next
        return " -> ".join(parts + ["None"])

    def count(self):
        """Đếm số node từ head."""
        total = 0
        current = self.head
        while current is not None:
            total += 1
            current = current.next
        return total

    def add_last(self, value):
        """Thêm value vào cuối."""
        new_node = Node(value)
        if self.tail is None:
            self.head = new_node
        else:
            self.tail.next = new_node
        self.tail = new_node

    def get(self, index):
        """Trả giá trị ở index, hoặc None nếu ngoài phạm vi."""
        if index < 0:
            return None
        current = self.head
        for _ in range(index):
            if current is None:
                return None
            current = current.next
        if current is None:
            return None
        return current.value

    def insert_at(self, index, value):
        """Chèn tại index. Trả True nếu thành công, False nếu sai chỉ số."""
        if index < 0:
            return False
        if index == 0:
            new_node = Node(value, self.head)
            self.head = new_node
            if self.tail is None:
                self.tail = new_node
            return True
        previous = self.head
        for _ in range(index - 1):
            if previous is None:
                return False
            previous = previous.next
        if previous is None:
            return False
        new_node = Node(value, previous.next)
        previous.next = new_node
        if new_node.next is None:
            self.tail = new_node
        return True

    def remove_at(self, index):
        """Xóa và trả giá trị ở index, hoặc None nếu ngoài phạm vi."""
        if index < 0 or self.head is None:
            return None
        if index == 0:
            target = self.head
            self.head = target.next
            if self.head is None:
                self.tail = None
            return target.value
        previous = self.head
        for _ in range(index - 1):
            if previous.next is None:
                return None
            previous = previous.next
        target = previous.next
        if target is None:
            return None
        previous.next = target.next
        if target is self.tail:
            self.tail = previous
        return target.value


def make_list():
    """Có sẵn. Danh sách mẫu KH101 đến KH105."""
    customers = PreorderList()
    for k in range(101, 106):
        customers.add_last("KH%d" % k)
    return customers


def check_code(customers, text):
    """Trả cặp (mã, lỗi). Khi có lỗi, mã là None."""
    code = text.strip().upper()
    if len(code) != 5 or not code.startswith("KH") or not all("0" <= c <= "9" for c in code[2:]):
        return None, "Mã khách phải có dạng KH và 3 chữ số"
    current = customers.head
    while current is not None:
        if current.value == code:
            return None, f"Khách {code} đã có trong danh sách"
        current = current.next
    return code, None


def parse_position(text, largest):
    """Trả cặp (vị trí, lỗi). Vị trí hợp lệ từ 1 đến largest."""
    try:
        position = int(text.strip())
    except (ValueError, AttributeError):
        return None, "Vị trí phải là số nguyên"
    if not 1 <= position <= largest:
        return None, f"Vị trí phải từ 1 đến {largest}"
    return position, None


def deposit(customers, text):
    """Trả (mã, vị trí) khi thành công, chuỗi lỗi khi thất bại."""
    code, error = check_code(customers, text)
    if error:
        return error
    position = customers.count() + 1
    customers.add_last(code)
    return code, position


def prioritize(customers, text, position_text):
    """Kiểm tra mã trước vị trí rồi chèn khách ưu tiên."""
    code, error = check_code(customers, text)
    if error:
        return error
    position, error = parse_position(position_text, customers.count() + 1)
    if error:
        return error
    customers.insert_at(position - 1, code)
    return code, position


def cancel_at(customers, position_text):
    """Trả (mã, vị trí) đã hủy hoặc chuỗi lỗi."""
    size = customers.count()
    if size == 0:
        return "Danh sách đặt cọc đang trống"
    position, error = parse_position(position_text, size)
    if error:
        return error
    return customers.remove_at(position - 1), position


def page(customers, start_text):
    """Trả các cặp (vị trí, mã) của một trang hoặc chuỗi lỗi."""
    position, error = parse_position(start_text, customers.count())
    if error:
        return error
    current = customers.head
    for _ in range(position - 1):
        current = current.next
    result = []
    while current is not None and len(result) < PAGE_SIZE:
        result.append((position, current.value))
        current = current.next
        position += 1
    return result
