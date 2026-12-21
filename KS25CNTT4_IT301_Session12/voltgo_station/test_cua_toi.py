"""Phần 1 (AI-0): bộ kiểm thử đơn vị tập trung vào trường hợp biên cho ctdl.py và lich_sac.py.
Tuân thủ C-06: chỉ dùng assert và try/except (không dùng pytest.raises).
"""
from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac


def _assert_loi(ham, loai_loi, thong_bao):
    """Kiểm tra hàm ném đúng loại ngoại lệ và đúng thông báo bằng try/except."""
    da_nem = False
    try:
        ham()
    except loai_loi as e:
        da_nem = True
        assert str(e) == thong_bao, f"Mong đợi '{thong_bao}', thực tế '{e}'"
    assert da_nem, f"Không ném ngoại lệ {loai_loi.__name__}"


def test_queue_rong_va_thong_bao_loi():
    q = LinkedQueue()
    assert q.is_empty() is True
    assert q.size() == 0
    assert q.head is None and q.tail is None
    assert q.to_list() == []
    _assert_loi(q.dequeue, IndexError, "hàng đợi rỗng")
    _assert_loi(q.peek, IndexError, "hàng đợi rỗng")
    assert q.roi_hang("X") is False
    assert q.size() == 0 and q.head is None and q.tail is None


def test_queue_mot_phan_tu_lay_het_roi_them_lai():
    q = LinkedQueue()
    q.enqueue("A")
    assert q.is_empty() is False
    assert q.size() == 1
    assert q.head is q.tail and q.head.value == "A"
    assert q.peek() == "A"

    # Lấy hết phải đặt lại head = tail = None, _size = 0
    assert q.dequeue() == "A"
    assert q.is_empty() is True
    assert q.size() == 0
    assert q.head is None and q.tail is None
    _assert_loi(q.dequeue, IndexError, "hàng đợi rỗng")

    # Thêm lại nhiều phần tử sau khi đã rỗng
    q.enqueue("B")
    q.enqueue("C")
    assert q.size() == 2
    assert q.head.value == "B" and q.tail.value == "C"
    assert q.to_list() == ["B", "C"]
    assert q.dequeue() == "B"
    assert q.dequeue() == "C"
    assert q.head is None and q.tail is None and q.size() == 0


def test_queue_roi_hang_duy_nhat_va_khong_co():
    q = LinkedQueue()
    q.enqueue("A")
    assert q.roi_hang("Z") is False
    assert q.to_list() == ["A"] and q.size() == 1
    assert q.head.value == "A" and q.tail.value == "A"

    # Xoá phần tử duy nhất rồi thêm lại
    assert q.roi_hang("A") is True
    assert q.to_list() == [] and q.size() == 0
    assert q.head is None and q.tail is None
    q.enqueue("B")
    assert q.head is q.tail and q.head.value == "B" and q.size() == 1


def test_queue_roi_hang_dau_giua_cuoi_va_trung_lap():
    q = LinkedQueue()
    for x in ["A", "B", "C", "B", "D"]:
        q.enqueue(x)

    # Trùng lặp: chỉ bỏ node đầu tiên có giá trị "B"
    assert q.roi_hang("B") is True
    assert q.to_list() == ["A", "C", "B", "D"]
    assert q.size() == 4 and q.head.value == "A" and q.tail.value == "D"

    # Xoá phần tử ở đầu
    assert q.roi_hang("A") is True
    assert q.to_list() == ["C", "B", "D"]
    assert q.size() == 3 and q.head.value == "C" and q.tail.value == "D"

    # Xoá phần tử ở cuối: tail phải trỏ về "B", thêm tiếp phải nối đúng
    assert q.roi_hang("D") is True
    assert q.to_list() == ["C", "B"]
    assert q.size() == 2 and q.head.value == "C" and q.tail.value == "B"
    assert q.tail.next is None
    q.enqueue("E")
    assert q.to_list() == ["C", "B", "E"]
    assert q.size() == 3 and q.tail.value == "E"

    # Xoá phần tử không tồn tại không làm đổi trạng thái
    assert q.roi_hang("K") is False
    assert q.to_list() == ["C", "B", "E"]
    assert q.size() == 3 and q.head.value == "C" and q.tail.value == "E"


def test_stack_rong_mot_phan_tu_va_clear():
    s = LinkedStack()
    assert s.is_empty() is True
    assert s.size() == 0
    _assert_loi(s.pop, IndexError, "ngăn xếp rỗng")
    _assert_loi(s.peek, IndexError, "ngăn xếp rỗng")

    s.push("X")
    assert s.is_empty() is False and s.size() == 1
    assert s.peek() == "X" and s.size() == 1
    assert s.pop() == "X"
    assert s.is_empty() is True and s.size() == 0 and s.head is None
    _assert_loi(s.pop, IndexError, "ngăn xếp rỗng")

    # Thêm nhiều phần tử, clear rồi thêm lại
    for x in [10, 20, 30]:
        s.push(x)
    assert s.size() == 3 and s.peek() == 30
    s.clear()
    assert s.is_empty() is True and s.size() == 0 and s.head is None
    _assert_loi(s.peek, IndexError, "ngăn xếp rỗng")

    s.push(99)
    assert s.size() == 1 and s.pop() == 99 and s.is_empty() is True


def test_lich_sac_rong_va_trung_va_huy_khong_co():
    lich = LichSac()
    assert lich.hoan_tac() is None
    assert lich.lam_lai() is None
    assert lich.huy_lich("51K-111.11") is False

    lich.dat_lich("51K-111.11")
    _assert_loi(lambda: lich.dat_lich("51K-111.11"), ValueError, "Xe đã có lịch sạc")
    assert lich.ds_lich == ["51K-111.11"]

    # Đưa một thao tác sang ngăn xếp làm lại, sau đó thử thao tác thất bại
    assert lich.hoan_tac() == "51K-111.11"
    assert lich.ds_lich == []
    assert lich.huy_lich("51K-999.99") is False
    # Thao tác thất bại không được xoá ngăn xếp làm lại
    assert lich.lam_lai() == "51K-111.11"
    assert lich.ds_lich == ["51K-111.11"]

    # Thử dat_lich trùng khi đang có thao tác chờ làm lại
    lich.dat_lich("51K-222.22")
    assert lich.hoan_tac() == "51K-222.22"
    _assert_loi(lambda: lich.dat_lich("51K-111.11"), ValueError, "Xe đã có lịch sạc")
    assert lich.lam_lai() == "51K-222.22"
    assert lich.ds_lich == ["51K-111.11", "51K-222.22"]


def test_lich_sac_huy_dau_giua_cuoi_hoan_tac_lam_lai():
    lich = LichSac()
    for bs in ["51K-111.11", "51K-222.22", "51K-333.33", "51K-444.44"]:
        lich.dat_lich(bs)

    # Huỷ ở đầu, giữa và cuối
    assert lich.huy_lich("51K-111.11") is True   # vị trí 0
    assert lich.huy_lich("51K-333.33") is True   # vị trí 1
    assert lich.huy_lich("51K-444.44") is True   # vị trí 1 (cuối)
    assert lich.ds_lich == ["51K-222.22"]

    # Hoàn tác theo thứ tự ngược lại phải trả về đúng vị trí cũ
    assert lich.hoan_tac() == "51K-444.44"
    assert lich.ds_lich == ["51K-222.22", "51K-444.44"]
    assert lich.hoan_tac() == "51K-333.33"
    assert lich.ds_lich == ["51K-222.22", "51K-333.33", "51K-444.44"]
    assert lich.hoan_tac() == "51K-111.11"
    assert lich.ds_lich == ["51K-111.11", "51K-222.22", "51K-333.33", "51K-444.44"]

    # Làm lại hai lần rồi lại hoàn tác để kiểm tra lam_lai đẩy lại vào _lich_su
    assert lich.lam_lai() == "51K-111.11"
    assert lich.ds_lich == ["51K-222.22", "51K-333.33", "51K-444.44"]
    assert lich.lam_lai() == "51K-333.33"
    assert lich.ds_lich == ["51K-222.22", "51K-444.44"]
    assert lich.hoan_tac() == "51K-333.33"
    assert lich.ds_lich == ["51K-222.22", "51K-333.33", "51K-444.44"]
    assert lich.hoan_tac() == "51K-111.11"
    assert lich.ds_lich == ["51K-111.11", "51K-222.22", "51K-333.33", "51K-444.44"]


def test_lich_sac_thao_tac_moi_sau_hoan_tac_xoa_lam_lai():
    # Trường hợp 1: dat_lich mới sau khi hoàn tác
    lich = LichSac()
    lich.dat_lich("51K-111.11")
    lich.dat_lich("51K-222.22")
    assert lich.hoan_tac() == "51K-222.22"
    lich.dat_lich("51K-333.33")
    assert lich.lam_lai() is None
    assert lich.ds_lich == ["51K-111.11", "51K-333.33"]

    # Trường hợp 2: huy_lich thành công sau khi hoàn tác
    assert lich.hoan_tac() == "51K-333.33"
    assert lich.huy_lich("51K-111.11") is True
    assert lich.lam_lai() is None
    assert lich.ds_lich == []

    # Hoàn tác hết về rỗng rồi gọi thêm một lần nữa trả None
    assert lich.hoan_tac() == "51K-111.11"
    assert lich.hoan_tac() == "51K-111.11"
    assert lich.hoan_tac() is None
    assert lich.ds_lich == []
