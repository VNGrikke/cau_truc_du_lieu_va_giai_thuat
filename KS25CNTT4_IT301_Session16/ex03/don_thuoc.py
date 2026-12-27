"""Gom đơn thuốc theo khách cho Nhà thuốc An Khang: tạo đơn, tra đơn của khách, thuốc mua nhiều nhất, hủy đơn."""

import re


def normalize_phone(phone_text):
    """Bỏ khoảng trắng và kiểm tra số điện thoại trước khi dùng làm khóa."""
    phone = "".join(phone_text.split())
    if not re.fullmatch(r"0[0-9]{9}", phone):
        raise ValueError("Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0")
    return phone


def make_book():
    """Có sẵn. Sổ đơn mẫu: 3 đơn của 2 khách."""
    book = {"orders": {}, "by_phone": {}, "next": 1}
    for phone, items in (("0912345678", "PARA x2, VITC x1"), ("0987654321", "AMOX x1"), ("0912345678", "VITC x3")):
        add_order(book, phone, items)
    return book


def parse_items(text):
    """List (mã thuốc, số lượng) từ chuỗi kiểu "PARA x2, VITC x1"."""
    items = []
    seen = set()
    for part in text.split(","):
        part = part.strip()
        match = re.fullmatch(r"([A-Za-z0-9]{2,8})\s+[xX](10|[1-9])", part)
        if not match:
            raise ValueError(f"Dòng thuốc sai dạng: {part}")
        medicine = match.group(1).upper()
        if medicine in seen:
            raise ValueError(f"Thuốc lặp trong đơn: {medicine}")
        seen.add(medicine)
        items.append((medicine, int(match.group(2))))
    return items


def add_order(book, phone_text, items_text):
    """Tạo đơn mới; trả mã đơn DTxxxx."""
    phone = normalize_phone(phone_text)
    items = parse_items(items_text)
    # Chỉ cấp mã sau khi cả số điện thoại và các dòng thuốc hợp lệ.
    order_id = f"DT{book['next']:04d}"
    book["next"] += 1
    book["orders"][order_id] = {"phone": phone, "items": items}
    book["by_phone"].setdefault(phone, []).append(order_id)
    return order_id


def orders_of(book, phone_text):
    """List mã đơn của khách theo thứ tự tạo."""
    phone = normalize_phone(phone_text)
    if phone not in book["by_phone"]:
        raise ValueError(f"Khách {phone} chưa có đơn")
    # Trả bản sao để người gọi không sửa chỉ mục của sổ.
    return book["by_phone"][phone].copy()


def top_medicine(book, phone_text):
    """(mã thuốc, tổng số lượng) khách mua nhiều nhất; bằng nhau thì thuốc xuất hiện trước."""
    counts = {}
    for order_id in orders_of(book, phone_text):
        for medicine, quantity in book["orders"][order_id]["items"]:
            counts[medicine] = counts.get(medicine, 0) + quantity
    # Dict giữ thứ tự xuất hiện, nên max chọn thuốc đầu tiên khi bằng nhau.
    return max(counts.items(), key=lambda item: item[1])


def cancel_order(book, order_text):
    """Hủy đơn; trả số điện thoại của đơn."""
    order_id = order_text.strip().upper()
    if order_id not in book["orders"]:
        raise ValueError(f"Không có đơn {order_id}")
    phone = book["orders"][order_id]["phone"]
    book["by_phone"][phone].remove(order_id)
    if not book["by_phone"][phone]:
        del book["by_phone"][phone]
    del book["orders"][order_id]
    return phone
