"""Định dạng số tiền và tạo dòng biên lai chuyển tiền."""


def format_money(amount):
    """Trả về số nguyên với dấu chấm ngăn cách nhóm ba chữ số."""
    
    if amount < 0:
        return "-" + format_money(-amount)

    # Trường hợp cơ sở: số có tối đa ba chữ số không cần dấu phân cách.
    if amount < 1000:
        return str(amount)

    # Định dạng phần đầu trước, rồi đệm nhóm cuối luôn đủ ba chữ số.
    leading = format_money(amount // 1000)
    print(leading)
    trailing = str(amount % 1000).zfill(3)  
    print(trailing)
    return leading + "." + trailing




def receipt_line(name, amount):
    """Tạo dòng biên lai với tên đã chuẩn hóa khoảng trắng."""
    normalized_name = " ".join(name.split())
    if not normalized_name:
        normalized_name = "Không rõ người nhận"
    return "Chuyển tiền cho " + normalized_name + ": " + format_money(amount) + "đ"


# if __name__ == "__main__":
#     for amount in [0, 950, 1000, 1005, 45000, 1234567, 1000005, 2500000000, -1500000]:
#         print(format_money(amount))
#     print(receipt_line("  Nguyễn   Văn An  ", 1005000))
#     print(receipt_line("   ", 20000))
