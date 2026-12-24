class HashTable:
    def __init__(self, capacity=8):
        self._capacity = capacity
        self._buckets = [[] for _ in range(capacity)]   # mỗi ô là một list riêng
        self._size = 0

    def _index(self, key):
        h = 0
        for ch in key:
            h = h * 31 + ord(ch)
        return h % self._capacity

    def put(self, key, value):
        bucket = self._buckets[self._index(key)]
        for pair in bucket:
            if pair[0] == key:          # khóa đã có: cập nhật giá trị
                pair[1] = value
                return
        bucket.append([key, value])     # khóa mới: thêm vào cuối danh sách của ô
        self._size += 1

    def get(self, key, default=None):
        bucket = self._buckets[self._index(key)]
        for pair in bucket:
            if pair[0] == key:
                return pair[1]
        return default

    def size(self):
        return self._size



