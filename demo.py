class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next

class LinkList:
    def __init__(self):
        self.head = None    # bài sẽ phát tiếp theo
        self.tail = None  
        self.size = 0



queue = LinkList()
queue.head = Node("YC1", Node("YC2", Node("YC3", Node("YC4"))))


def print_node(self):
    current = self.head
    while current is not None:
        print(current.value)
        current = current.next

def revert(self):
    current = self.head
    pre = None
    self.tail = self.head          # head cũ sẽ thành tail

    while current is not None:
        next_node = current.next   # 1. lưu node kế tiếp trước
        current.next = pre         # 2. đảo chiều liên kết
        pre = current              # 3. dịch pre lên
        current = next_node        # 4. dịch current lên

    self.head = pre                # pre đang là node cuối cũ
    return self

new_queue = revert(queue)

print_node(new_queue)
        