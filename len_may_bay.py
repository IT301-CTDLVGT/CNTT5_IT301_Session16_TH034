"""Thứ tự lên máy bay của Vietjet Air: theo nhóm ưu tiên, rồi hàng ghế từ cuối máy bay lên."""

GROUPS = ["Hỗ trợ đặc biệt", "SkyBoss", "Thường"]


def make_passengers():
    """Có sẵn. Dữ liệu mẫu: list hành khách [mã vé, nhóm, ghế] theo thứ tự check-in."""
    return [["VJ1001", "Thường", "12C"], ["VJ1002", "SkyBoss", "2A"], ["VJ1003", "Thường", "31F"],
            ["VJ1004", "Hỗ trợ đặc biệt", "18B"], ["VJ1005", "Thường", "31A"], ["VJ1006", "SkyBoss", "1C"]]


def parse_seat(text):
    """Ghế dạng <hàng 1-40><chữ A-F>, ví dụ 31F; trả (hàng, chữ); sai thì ValueError."""
    cleaned = str(text).strip().upper()
    error_message = "Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F"

    # Ghế hợp lệ phải có ít nhất 2 ký tự (hàng 1-40 + 1 chữ cái A-F)
    if len(cleaned) < 2:
        raise ValueError(error_message)

    row_part = cleaned[:-1]
    letter = cleaned[-1]

    # Kiểm tra phần hàng chỉ gồm chữ số ASCII và chữ ghế thuộc A..F
    if not (row_part.isascii() and row_part.isdigit() and letter in ("A", "B", "C", "D", "E", "F")):
        raise ValueError(error_message)

    row = int(row_part)
    # Kiểm tra miền hàng 1..40 và không chấp nhận số 0 vô nghĩa ở đầu (như 0A, 01A)
    if not (1 <= row <= 40) or row_part != str(row):
        raise ValueError(error_message)

    return row, letter


def group_rank(name):
    """Hạng của nhóm (0, 1, 2), không phân biệt hoa thường; sai thì ValueError."""
    cleaned = str(name).strip().lower()
    for index, group_name in enumerate(GROUPS):
        if group_name.lower() == cleaned:
            return index
    raise ValueError("Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường")


def check_in(passengers, ticket, group, seat):
    """Thêm hành khách; trả mã vé đã viết hoa."""
    normalized_ticket = str(ticket).strip().upper()

    # Mã vé phải có dạng VJ và đúng 4 chữ số ASCII
    if not (
        len(normalized_ticket) == 6
        and normalized_ticket[:2] == "VJ"
        and normalized_ticket[2:].isascii()
        and normalized_ticket[2:].isdigit()
    ):
        raise ValueError("Mã vé phải có dạng VJ và 4 chữ số")

    # Kiểm tra trùng mã vé (không phân biệt hoa thường)
    for passenger in passengers:
        if passenger[0].upper() == normalized_ticket:
            raise ValueError(f"Hành khách đã check-in: {normalized_ticket}")

    # Chuẩn hóa tên nhóm và ghế
    rank = group_rank(group)
    canonical_group = GROUPS[rank]

    row, letter = parse_seat(seat)
    canonical_seat = f"{row}{letter}"

    # Kiểm tra ghế đã có người ngồi chưa
    for passenger in passengers:
        if passenger[2].upper() == canonical_seat:
            raise ValueError(f"Ghế {canonical_seat} đã có người")

    passengers.append([normalized_ticket, canonical_group, canonical_seat])
    return normalized_ticket


def boarding_key(passenger):
    """Khóa so sánh 3 tiêu chí: (hạng nhóm tăng, -hàng ghế để hàng lớn trước, chữ ghế tăng)."""
    rank = group_rank(passenger[1])
    row, letter = parse_seat(passenger[2])
    return (rank, -row, letter)


def boarding_order(passengers):
    """List MỚI theo thứ tự lên máy bay; Insertion sort, không sửa passengers."""
    # Sao chép sâu danh sách để không làm thay đổi thứ tự check-in gốc
    ordered = [passenger[:] for passenger in passengers]

    # Insertion sort tăng dần theo khóa boarding_key
    for i in range(1, len(ordered)):
        current = ordered[i]
        current_key = boarding_key(current)
        j = i - 1
        while j >= 0 and boarding_key(ordered[j]) > current_key:
            ordered[j + 1] = ordered[j]
            j -= 1
        ordered[j + 1] = current

    return ordered


def board(passengers, k_text):
    """Mời k khách đầu theo thứ tự lên máy bay (k từ 1 đến số khách đang chờ); xóa họ khỏi danh sách; trả list mã vé."""
    total = len(passengers)
    if total == 0:
        raise ValueError("Không còn khách chờ")

    k_error = f"Số khách phải từ 1 đến {total}"
    k_str = str(k_text).strip()
    try:
        k = int(k_str)
    except ValueError as exc:
        raise ValueError(k_error) from exc

    if not (1 <= k <= total):
        raise ValueError(k_error)

    # Lấy k khách đầu theo thứ tự lên máy bay và xóa khỏi danh sách chờ gốc
    ordered = boarding_order(passengers)
    selected_tickets = [passenger[0] for passenger in ordered[:k]]
    selected_set = set(selected_tickets)
    passengers[:] = [passenger for passenger in passengers if passenger[0] not in selected_set]

    return selected_tickets
