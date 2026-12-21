"""Phần 2 (AI-1): điều phối hàng chờ hai mức ưu tiên tại trạm sạc VoltGo."""
from collections import deque
import re

from ctdl import LinkedQueue

_MAU_BIEN_SO = re.compile(r"^[0-9]{2}[A-Z]-[0-9]{3}\.[0-9]{2}$")


def chuan_hoa_bien_so(bien_so_text):
    """Chuẩn hoá biển số (cắt khoảng trắng, viết hoa) và kiểm tra định dạng hợp lệ.
    Sai định dạng báo ValueError("Biển số không hợp lệ")."""
    if not isinstance(bien_so_text, str):
        raise ValueError("Biển số không hợp lệ")
    bien_so = bien_so_text.strip().upper()
    if _MAU_BIEN_SO.fullmatch(bien_so) is None:
        raise ValueError("Biển số không hợp lệ")
    return bien_so


def _doc_phan_tram_pin(pin_text):
    """Chuyển pin_text thành số nguyên trong [0, 100]; sai báo ValueError."""
    thong_bao = "Pin phải là số nguyên từ 0 đến 100"
    if isinstance(pin_text, bool):
        raise ValueError(thong_bao)
    if isinstance(pin_text, int):
        pin = pin_text
    elif isinstance(pin_text, str):
        chuoi = pin_text.strip()
        if not chuoi or not chuoi.isascii() or not chuoi.isdigit():
            raise ValueError(thong_bao)
        pin = int(chuoi)
    else:
        raise ValueError(thong_bao)
    if not (0 <= pin <= 100):
        raise ValueError(thong_bao)
    return pin


class TramSac:
    """Quản lý hàng ưu tiên (pin < 20%), hàng thường (pin >= 20%) và 5 xe vừa gọi."""

    def __init__(self):
        self.uu_tien = LinkedQueue()
        self.thuong = LinkedQueue()
        self.gan_day = deque(maxlen=5)
        self._dem_uu_tien_lien_tiep = 0

    def _co_trong_hang(self, hang, bien_so):
        current = hang.head
        while current is not None:
            if current.value == bien_so:
                return True
            current = current.next
        return False

    def xe_den(self, bien_so_text, pin_text):
        """Xếp xe vào hàng ưu tiên (pin < 20) hoặc hàng thường (pin >= 20)."""
        bien_so = chuan_hoa_bien_so(bien_so_text)
        pin = _doc_phan_tram_pin(pin_text)
        if self._co_trong_hang(self.uu_tien, bien_so) or self._co_trong_hang(self.thuong, bien_so):
            raise ValueError("Xe đã có trong hàng chờ")
        if pin < 20:
            self.uu_tien.enqueue(bien_so)
            return ("uu_tien", bien_so)
        self.thuong.enqueue(bien_so)
        return ("thuong", bien_so)

    def goi_xe(self):
        """Gọi xe ưu tiên trước; sau 3 xe ưu tiên liên tiếp nếu có xe thường thì gọi 1 xe thường."""
        if self.uu_tien.is_empty() and self.thuong.is_empty():
            return None

        # Sau 3 xe ưu tiên liên tiếp, nhường 1 lượt cho hàng thường nếu có xe chờ
        if (
            self.uu_tien.is_empty()
            or (self._dem_uu_tien_lien_tiep >= 3 and not self.thuong.is_empty())
        ):
            bien_so = self.thuong.dequeue()
            self._dem_uu_tien_lien_tiep = 0
        else:
            bien_so = self.uu_tien.dequeue()
            self._dem_uu_tien_lien_tiep += 1

        self.gan_day.append(bien_so)
        return bien_so

    def roi_hang(self, bien_so_text):
        """Chuẩn hoá biển số và xoá xe khỏi hàng ưu tiên trước, không có thì hàng thường."""
        bien_so = chuan_hoa_bien_so(bien_so_text)
        if self.uu_tien.roi_hang(bien_so):
            return True
        return self.thuong.roi_hang(bien_so)

    def so_xe_cho(self):
        """Trả về bộ (số xe ưu tiên, số xe thường)."""
        return (self.uu_tien.size(), self.thuong.size())
