SAMPLE_PASSENGERS = [
    ["AB123", "Nguyễn Minh An", 15],
    ["BK207", "Trần Thu Bình", 23],
    ["CK310", "Lê Hoàng Cường", 7],
    ["DN452", "Phạm Ngọc Dung", 20],
    ["HV518", "Võ Thanh Hà", 32],
    ["QT609", "Đỗ Quang Tùng", 0],
]
BAGGAGE_LIMIT = 20
def make_passengers():
    return [p[:] for p in SAMPLE_PASSENGERS]
def format_passenger(p):
    """Có sẵn. "AB123 | Nguyễn Minh An | 15 kg"."""
    return f"{p[0]} | {p[1]} | {p[2]} kg"
def normalize_code(text):
    """Đổi mã về chữ in hoa, bỏ khoảng trắng hai đầu; mã hợp lệ gồm đúng 2 chữ cái rồi 3 chữ số.
    Sai báo ValueError("Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số")."""
    if not isinstance(text, str):
        raise ValueError("Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số")
    cleaned = text.strip().upper()
    if (
        len(cleaned) != 5
        or not (cleaned[:2].isalpha() and cleaned[:2].isascii())
        or not (cleaned[2:].isdigit() and cleaned[2:].isascii())
    ):
        raise ValueError("Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số")
    return cleaned
def parse_count(text):
    """Đổi chuỗi thành số nguyên dương; sai báo ValueError("Số hành khách phải là số nguyên dương")."""
    if isinstance(text, bool) or not isinstance(text, (str, int)):
        raise ValueError("Số hành khách phải là số nguyên dương")
    if isinstance(text, str):
        cleaned = text.strip()
        if not cleaned or not (cleaned.isdigit() and cleaned.isascii()):
            raise ValueError("Số hành khách phải là số nguyên dương")
        value = int(cleaned)
    else:
        value = text
    if value <= 0:
        raise ValueError("Số hành khách phải là số nguyên dương")
    return value
def first_k(passengers, k):
    if k <= 0:
        return []
    return list(passengers[:k])
def last_k(passengers, k):
    if k <= 0:
        return []
    return list(passengers[-k:])
def find_linear(passengers, code):
    target = code.strip().upper()
    comparisons = 0
    for passenger in passengers:
        comparisons += 1
        if passenger[0] == target:
            return passenger, comparisons
    return None, comparisons
def find_early_stop(passengers, code):
    target = code.strip().upper()
    comparisons = 0
    for passenger in passengers:
        comparisons += 1
        current_code = passenger[0]
        if current_code == target:
            return passenger, comparisons
        # Danh sách đã xếp tăng dần nên vượt qua target thì không thể xuất hiện ở phía sau.
        if current_code > target:
            return None, comparisons
    return None, comparisons
def check_in(passengers, code_text, name, kg_text):
    code = normalize_code(code_text)
    existing, _ = find_early_stop(passengers, code)
    if existing is not None:
        raise ValueError(f"Mã đặt chỗ {code} đã check-in")
    if not isinstance(name, str) or not name.strip():
        raise ValueError("Họ tên không được để trống")
    clean_name = name.strip()
    if isinstance(kg_text, bool):
        raise ValueError("Hành lý phải là số nguyên từ 0 đến 40 kg")
    try:
        kg = int(str(kg_text).strip())
    except ValueError as error:
        raise ValueError("Hành lý phải là số nguyên từ 0 đến 40 kg") from error
    if kg < 0 or kg > 40:
        raise ValueError("Hành lý phải là số nguyên từ 0 đến 40 kg")
    # Tìm vị trí đầu tiên có mã lớn hơn code rồi dịch các phần tử sau để chèn: tốn O(n).
    insert_index = 0
    while insert_index < len(passengers) and passengers[insert_index][0] < code:
        insert_index += 1
    passengers.insert(insert_index, [code, clean_name, kg])
    return insert_index + 1
def baggage_stats(passengers):
    total_kg = 0
    over_limit_count = 0
    # Chỉ cộng dồn trên hai biến nguyên, không tạo list trung gian nên bộ nhớ phụ O(1).
    for passenger in passengers:
        kg = passenger[2]
        total_kg += kg
        if kg > BAGGAGE_LIMIT:
            over_limit_count += 1
    return total_kg, over_limit_count
