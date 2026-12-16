"""Test có sẵn của bài thực hành về nhà Session 08 (Phần A, B). Chạy: python -m pytest -q test_bang_tin.py"""
import hashlib

from bang_tin import ANSWERS, NoticeBoard, archive_old, latest, pin, post


def build(ids):
    """Đăng lần lượt các mã; mã đăng sau cùng đứng đầu bảng tin."""
    board = NoticeBoard()
    for nid in ids:
        post(board, nid)
    return board


def norm(text):
    return text.replace(" ", "").replace("^2", "²").lower()


# Mã băm của đáp án đúng: không đọc ra được đáp án, chỉ so được câu trả lời của em.
EXPECTED = {
    "post": "e35bcee755c1",
    "pin_xau_nhat": "66b07a39af8a",
    "archive_old": "3f7667e5cbae",
    "list_post_dau": "e8ae6843c72e",
}


def test_post_newest_first():
    board = build(["TB101", "TB102", "TB103"])
    assert board.to_text() == "TB103 -> TB102 -> TB101 -> None"
    assert board.head.value == "TB103"
    assert board.tail.value == "TB101"
    assert board.size == 3


def test_post_into_empty():
    board = build(["TB101"])
    assert board.head is board.tail
    assert board.size == 1


def test_latest():
    board = build(["TB101", "TB102", "TB103", "TB104"])
    assert latest(board, 2) == ["TB104", "TB103"]
    assert latest(board, 10) == ["TB104", "TB103", "TB102", "TB101"]
    assert latest(NoticeBoard(), 3) == []


def test_pin_middle():
    board = build(["TB101", "TB102", "TB103"])
    assert pin(board, "TB102") is True
    assert board.to_text() == "TB102 -> TB103 -> TB101 -> None"
    assert board.size == 3


def test_pin_missing():
    board = build(["TB101", "TB102"])
    assert pin(board, "TB999") is False
    assert board.to_text() == "TB102 -> TB101 -> None"


def test_archive_old():
    board = build(["TB101", "TB102", "TB103", "TB104", "TB105"])
    assert archive_old(board, 2) == ["TB103", "TB102", "TB101"]
    assert board.to_text() == "TB105 -> TB104 -> None"
    assert board.size == 2


def test_archive_keep_all():
    board = build(["TB101", "TB102"])
    assert archive_old(board, 5) == []
    assert board.to_text() == "TB102 -> TB101 -> None"
    assert board.size == 2


def test_answers():
    for key, digest in EXPECTED.items():
        got = hashlib.sha256((key + ":" + norm(ANSWERS[key])).encode()).hexdigest()[:12]
        assert got == digest, f"ANSWERS[{key!r}] chưa đúng"
