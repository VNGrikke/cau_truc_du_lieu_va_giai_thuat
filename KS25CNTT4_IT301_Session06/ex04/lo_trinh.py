"""Nghiệp vụ lộ trình giao hàng trong ngày của một tài xế Ahamove.

Lộ trình là list tên các điểm dừng theo thứ tự đi. Điểm dừng đánh số từ 1 khi giao tiếp với tài xế.
Các thao tác tự dịch phần tử bằng vòng lặp và đếm số lần dịch, không dùng insert, pop(i), reverse, [::-1], reversed.
"""

SAMPLE = ["Kho Quận 1", "Chợ Bến Thành", "Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền"]


def make_route():
    """Có sẵn. Trả về bản sao lộ trình mẫu."""
    return SAMPLE[:]


def check_name(name):
    """Có sẵn. Tên điểm dừng đã bỏ khoảng trắng hai đầu; rỗng hoặc dài quá 40 ký tự báo ValueError."""
    name = name.strip()
    if not name or len(name) > 40:
        raise ValueError("Tên điểm dừng phải có từ 1 đến 40 ký tự")
    return name


def insert_stop(route, pos, name):
    """Chèn điểm dừng vào vị trí pos (1 đến len(route) + 1), trả về số điểm phải dịch sang phải.
    Vị trí sai báo ValueError("Vị trí phải từ 1 đến <len + 1>"). Thêm một ô ở cuối rồi dịch từ cuối về vị trí cần chèn."""
    name = check_name(name)
    original_length = len(route)
    if not isinstance(pos, int) or not 1 <= pos <= original_length + 1:
        raise ValueError(f"Vị trí phải từ 1 đến {original_length + 1}")

    route.append(name)
    write_index = original_length
    target_index = pos - 1
    shifted_count = 0
    # Dịch từ phải sang trái để không ghi đè điểm chưa chuyển; mỗi điểm
    # phía sau vị trí chèn chỉ được dời đúng một lần, tổng thời gian O(n).
    while write_index > target_index:
        route[write_index] = route[write_index - 1]
        write_index -= 1
        shifted_count += 1

    route[target_index] = name
    return shifted_count

def remove_stop(route, pos):
    """Xóa điểm dừng ở vị trí pos (1 đến len(route)), trả về (tên điểm đã xóa, số điểm phải dịch sang trái).
    Lộ trình rỗng hoặc vị trí sai báo ValueError("Vị trí phải từ 1 đến <len>"). Dịch rồi bỏ ô cuối bằng pop()."""
    route_length = len(route)
    if not isinstance(pos, int) or not 1 <= pos <= route_length:
        raise ValueError(f"Vị trí phải từ 1 đến {route_length}")

    target_index = pos - 1
    removed_name = route[target_index]
    shifted_count = 0
    # Dịch từ trái sang phải để mỗi ô nhận đúng phần tử kế tiếp chưa đọc.
    for index in range(target_index, route_length - 1):
        route[index] = route[index + 1]
        shifted_count += 1

    route.pop()
    return removed_name, shifted_count


def reverse_range(route, i, j):
    """Đảo ngược đoạn route[i..j] (chỉ số tính từ 0, gồm cả hai đầu) tại chỗ bằng hai chỉ số; trả về số lần đổi chỗ."""
    swap_count = 0
    # Hai đầu tiến vào giữa; dùng O(1) bộ nhớ phụ và đổi mỗi cặp một lần.
    while i < j:
        route[i], route[j] = route[j], route[i]
        i += 1
        j -= 1
        swap_count += 1
    return swap_count


def reverse_route(route):
    """Đảo ngược cả lộ trình tại chỗ, trả về số lần đổi chỗ."""
    return reverse_range(route, 0, len(route) - 1)


def rotate_route(route, k):
    """Xoay lộ trình để bắt đầu từ điểm dừng thứ k (1 đến len(route)); các điểm trước nó chuyển xuống cuối, giữ thứ tự.
    Tại chỗ, không cắt lát, không tạo list mới: đảo đoạn đầu, đảo đoạn sau, rồi đảo cả list. Trả về số lần đổi chỗ.
    Vị trí sai báo ValueError("Vị trí phải từ 1 đến <len>")."""
    route_length = len(route)
    if not isinstance(k, int) or not 1 <= k <= route_length:
        raise ValueError(f"Vị trí phải từ 1 đến {route_length}")
    if k == 1:
        return 0

    first_part_end = k - 2
    second_part_start = k - 1
    # Đảo hai đoạn rồi toàn list; tổng thời gian O(n), bộ nhớ phụ O(1).
    swap_count = reverse_range(route, 0, first_part_end)
    swap_count += reverse_range(route, second_part_start, route_length - 1)
    swap_count += reverse_range(route, 0, route_length - 1)
    return swap_count
