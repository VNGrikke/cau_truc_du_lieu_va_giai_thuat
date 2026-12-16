"""Test do AI viết kèm ai_bang_tin.py. Chạy: python -m pytest -q test_ai_bang_tin.py"""
from ai_bang_tin import count_with_prefix, oldest, remove_all
from bang_tin import Node, NoticeBoard


def chain(ids):
    """Tạo bảng tin bằng cách nối node có sẵn (không cần post), gán head, tail, size."""
    board = NoticeBoard()
    for nid in reversed(ids):
        board.head = Node(nid, board.head)
        if board.tail is None:
            board.tail = board.head
    board.size = len(ids)
    return board


def test_remove_all_two_places():
    board = chain(["TB1", "KT2", "TB1", "TB3"])
    assert remove_all(board, "TB1") == 2
    assert board.to_text() == "KT2 -> TB3 -> None"
    assert board.size == 2


def test_remove_all_missing():
    board = chain(["TB1", "TB2"])
    assert remove_all(board, "TB9") == 0
    assert board.to_text() == "TB1 -> TB2 -> None"


def test_count_with_prefix():
    assert count_with_prefix(chain(["KT1", "TB2", "KT3"]), "KT") == 2
    assert count_with_prefix(chain([]), "KT") == 0


def test_oldest():
    assert oldest(chain(["TB3", "TB2", "TB1"])) == "TB1"


def test_em_remove_all_adjacent():
    board = chain(["TB101", "KT001", "KT001", "TB102"])
    assert remove_all(board, "KT001") == 2
    assert board.to_text() == "TB101 -> TB102 -> None"
    assert board.size == 2
    assert board.tail is board.head.next
    assert board.tail.next is None


def test_em_remove_all_tail():
    board = chain(["TB101", "KT001", "TB102"])
    assert remove_all(board, "TB102") == 1
    assert board.to_text() == "TB101 -> KT001 -> None"
    assert board.size == 2
    assert board.tail is board.head.next
    assert board.tail.next is None


def test_em_remove_all_empty_and_all_match():
    empty = chain([])
    assert remove_all(empty, "TB101") == 0
    assert empty.head is empty.tail is None
    assert empty.size == 0
    board = chain(["TB101", "TB101", "TB101"])
    assert remove_all(board, "TB101") == 3
    assert board.head is board.tail is None
    assert board.size == 0


def test_em_count_with_prefix_boundaries():
    board = chain(["KT001", "KT002", "TB101", "KT003"])
    before = board.to_text()
    assert count_with_prefix(board, "KT") == 3
    assert count_with_prefix(board, "TB") == 1
    assert count_with_prefix(board, "X") == 0
    assert count_with_prefix(board, "") == 4
    assert count_with_prefix(chain([]), "KT") == 0
    assert board.to_text() == before
    assert board.size == 4
    assert board.tail.value == "KT003"


def test_em_oldest_empty():
    assert oldest(chain([])) is None


def test_em_oldest_single_and_after_remove():
    board = chain(["TB103", "TB102", "TB101"])
    assert remove_all(board, "TB101") == 1
    assert oldest(board) == "TB102"
    single = chain(["KT001"])
    assert oldest(single) == "KT001"
