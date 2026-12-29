"""Tra cứu mã sản phẩm trong kho trang sức PNJ: danh sách luôn xếp theo mã, tra và thêm bằng tìm kiếm nhị phân tự viết."""


def make_stock():
    """Có sẵn. Dữ liệu mẫu: list các cặp (mã sản phẩm, tên) đã xếp tăng dần theo mã."""
    return [("PNJ1003", "Nhẫn vàng 18K"), ("PNJ1008", "Dây chuyền bạc"), ("PNJ1012", "Bông tai kim cương"),
            ("PNJ1017", "Lắc tay vàng trắng"), ("PNJ1021", "Mặt dây ngọc trai"), ("PNJ1026", "Nhẫn cưới 14K"),
            ("PNJ1030", "Vòng tay bạc")]


def check_code(code):
    """Mã dạng PNJ và 4 chữ số (không phân biệt hoa thường); trả mã viết hoa."""
    clean = str(code).strip().upper()
    if len(clean) != 7 or not clean.startswith("PNJ") or not (clean[3:].isascii() and clean[3:].isdigit()):
        raise ValueError("Mã sản phẩm phải có dạng PNJ và 4 chữ số")
    return clean


def find_item(items, code):
    """Tìm kiếm nhị phân theo mã trên items đã xếp; trả (vị trí hoặc None, số lần xét items[mid]).

    Tự viết trên đoạn đóng [lo, hi]; không dùng bisect, in, index(); không sửa items.
    """
    target = check_code(code)
    lo = 0
    hi = len(items) - 1
    steps = 0
    while lo <= hi:
        mid = (lo + hi) // 2
        steps += 1
        mid_code = items[mid][0]
        if mid_code == target:
            return (mid, steps)
        if mid_code < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return (None, steps)


def insert_position(items, code):
    """Vị trí đầu tiên i có items[i][0] >= code (len(items) nếu code lớn hơn mọi mã). Tự viết, không dùng bisect."""
    target = check_code(code)
    lo = 0
    hi = len(items)
    while lo < hi:
        mid = (lo + hi) // 2
        if items[mid][0] < target:
            lo = mid + 1
        else:
            hi = mid
    return lo


def add_item(items, code, name):
    """Thêm sản phẩm vào đúng chỗ để items vẫn xếp theo mã; trả (mã chuẩn hóa, vị trí đã chèn)."""
    clean_code = check_code(code)
    pos, _ = find_item(items, clean_code)
    if pos is not None:
        raise ValueError(f"Mã sản phẩm đã có: {clean_code}")
    clean_name = name.strip()
    if len(clean_name) < 1 or len(clean_name) > 30:
        raise ValueError("Tên sản phẩm phải có từ 1 đến 30 ký tự")
    idx = insert_position(items, clean_code)
    items.insert(idx, (clean_code, clean_name))
    return (clean_code, idx)
