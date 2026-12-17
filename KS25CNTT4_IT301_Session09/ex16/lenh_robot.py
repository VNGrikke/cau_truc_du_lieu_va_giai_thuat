"""Giải nén chuỗi lệnh di chuyển cho robot xếp hàng trong kho Tiki."""


_DIRECTIONS = "LRUD"
_ERROR = "Chuỗi lệnh không hợp lệ"


def decode_v1(commands):
    """Giải nén bằng stack các cặp (buffer cha, số lần lặp).

    Duyệt mỗi ký tự đầu vào một lần. Bộ nhớ gồm stack và kết quả đã giải nén.
    """
    if not isinstance(commands, str):
        raise ValueError(_ERROR)
    current = []
    frames = []
    index = 0

    while index < len(commands):
        char = commands[index]
        if char in _DIRECTIONS:
            current.append(char)
            index += 1
        elif "0" <= char <= "9":
            start = index
            while index < len(commands) and "0" <= commands[index] <= "9":
                index += 1
            repeat = int(commands[start:index])
            if repeat == 0 or index >= len(commands) or commands[index] != "[":
                raise ValueError(_ERROR)
            frames.append((current, repeat))
            current = []
            index += 1
        elif char == "]":
            if not frames:
                raise ValueError(_ERROR)
            parent, repeat = frames.pop()
            parent.append("".join(current) * repeat)
            current = parent
            index += 1
        else:
            # '[' chỉ hợp lệ ngay sau một số, đã được tiêu thụ phía trên.
            raise ValueError(_ERROR)

    if frames:
        raise ValueError(_ERROR)
    return "".join(current)


def decode_v2(commands):
    """Giải nén bằng hai stack song song cho số lần lặp và buffer cha.

    Mỗi ký tự đầu vào được đọc một lần. Bộ nhớ phụ tỷ lệ với độ sâu lồng,
    ngoài các buffer và chuỗi kết quả cần thiết.
    """
    if not isinstance(commands, str):
        raise ValueError(_ERROR)
    repeat_stack = []
    buffer_stack = []
    current = []
    index = 0

    while index < len(commands):
        char = commands[index]
        if char in _DIRECTIONS:
            current.append(char)
            index += 1
            continue

        if "0" <= char <= "9":
            number_start = index
            while index < len(commands) and "0" <= commands[index] <= "9":
                index += 1
            repeat = int(commands[number_start:index])
            if repeat <= 0 or index == len(commands) or commands[index] != "[":
                raise ValueError(_ERROR)
            repeat_stack.append(repeat)
            buffer_stack.append(current)
            current = []
            index += 1
            continue

        if char == "]" and repeat_stack:
            inner = "".join(current)
            repeat = repeat_stack.pop()
            current = buffer_stack.pop()
            current.append(inner * repeat)
            index += 1
            continue

        raise ValueError(_ERROR)

    if repeat_stack:
        raise ValueError(_ERROR)
    return "".join(current)


def route_message(commands):
    """Tóm tắt lộ trình bằng độ dài chính xác và tối đa 12 ký tự đầu.

    Bộ phân tích lặp giữ lại prefix giới hạn 12 ký tự, nên chuỗi lồng sâu
    không dùng đệ quy và không cần tạo toàn bộ kết quả chỉ để hiển thị.
    """
    if not isinstance(commands, str):
        return f"Từ chối: {_ERROR}"

    prefix = ""
    length = 0
    frames = []
    index = 0

    try:
        while index < len(commands):
            char = commands[index]
            if char in _DIRECTIONS:
                if len(prefix) < 12:
                    prefix += char
                length += 1
                index += 1
            elif "0" <= char <= "9":
                number_start = index
                while index < len(commands) and "0" <= commands[index] <= "9":
                    index += 1
                repeat = int(commands[number_start:index])
                if repeat <= 0 or index == len(commands) or commands[index] != "[":
                    return f"Từ chối: {_ERROR}"
                frames.append((prefix, length, repeat))
                prefix = ""
                length = 0
                index += 1
            elif char == "]" and frames:
                parent_prefix, parent_length, repeat = frames.pop()
                available = 12 - len(parent_prefix)
                if available > 0 and prefix:
                    prefix = parent_prefix + (prefix * repeat)[:available]
                else:
                    prefix = parent_prefix
                length = parent_length + length * repeat
                index += 1
            else:
                return f"Từ chối: {_ERROR}"
    except ValueError:
        return f"Từ chối: {_ERROR}"

    if frames:
        return f"Từ chối: {_ERROR}"
    shown = prefix if length <= 12 else prefix + "..."
    return f"{length} bước: {shown}"


if __name__ == "__main__":
    for cmd in ("3[R]U", "2[L3[R]]D", "10[U]", "R2[]L", "3[R", "2]R", "0[R]", "2[x]"):
        print(f"{cmd!r:12} -> {route_message(cmd)}")
    print("Lồng 3.000 tầng:", route_message("1[" * 3000 + "R" + "]" * 3000))
