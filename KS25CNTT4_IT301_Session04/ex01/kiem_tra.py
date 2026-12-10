"""Bộ kiểm tra 7 nhóm yêu cầu cho Highlands Membership CLI."""

import subprocess
import sys
import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from unittest.mock import patch

from tich_diem import count_big, largest, tier, total_points
from main import main


class MembershipTests(unittest.TestCase):
    def test_recursive_points_and_tiers(self):
        self.assertEqual(total_points([45000, 120000, 59000]), 21)
        self.assertEqual(total_points([9999, 10000]), 1)
        self.assertEqual(total_points([]), 0)
        self.assertEqual(tier(49), "Thành viên")
        self.assertEqual(tier(50), "Bạc")
        self.assertEqual(tier(100), "Vàng")
        self.assertEqual(tier(200), "Kim cương")

    def test_count_at_or_above_threshold(self):
        self.assertEqual(count_big([10000, 9999, 20000], 10000), 2)
        self.assertEqual(count_big([], 10000), 0)

    def test_largest_and_empty_history(self):
        self.assertEqual(largest([45000, 120000, 59000]), 120000)
        self.assertIsNone(largest([]))
        self.assertEqual(largest([7000]), 7000)
        output = StringIO()
        with patch("builtins.input", side_effect=["1", "4", "5"]):
            with redirect_stdout(output):
                main([])
        self.assertEqual(output.getvalue().count("Chưa có hóa đơn nào."), 2)

    def test_calculations_do_not_mutate_history(self):
        bills = [45000, 120000, 59000]
        original = bills[:]
        total_points(bills)
        count_big(bills, 50000)
        largest(bills)
        self.assertEqual(bills, original)

    def test_money_validation(self):
        result = run_cli("2\nabc\n2\n999\n2\n5000001\n5\n")
        message = "Lỗi: Số tiền phải là số nguyên từ 1.000 đến 5.000.000"
        self.assertEqual(result.count(message), 3)

    def test_threshold_validation_and_invalid_menu(self):
        result = run_cli("3\n0\n3\nabc\n9\n5\n")
        self.assertEqual(result.count("Lỗi: Ngưỡng phải là số nguyên dương"), 2)
        self.assertIn("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.", result)

    def test_cli_flow_and_exit_message(self):
        result = run_cli("1\n2\n95000\n3\n60000\n4\n5\n")
        self.assertIn("Điểm: 51 - Hạng: Bạc", result)
        self.assertIn("Đã thêm hóa đơn 95.000đ. Điểm mới: 60.", result)
        self.assertIn("Có 4 hóa đơn từ 60.000đ trở lên.", result)
        self.assertIn("Hóa đơn lớn nhất: 210.000đ", result)
        self.assertIn("Cảm ơn quý khách. Hẹn gặp lại!", result)


def run_cli(user_input):
    script_dir = Path(__file__).resolve().parent
    completed = subprocess.run(
        [sys.executable, str(script_dir / "main.py")],
        input=user_input,
        text=True,
        capture_output=True,
        cwd=script_dir,
        check=True,
    )
    return completed.stdout


if __name__ == "__main__":
    unittest.main(verbosity=2)
