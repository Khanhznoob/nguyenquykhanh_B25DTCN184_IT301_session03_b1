SAMPLE_ORDERS = [
    ["GH1001", "Nguyễn Văn An", "Cầu Giấy", 350000],
    ["GH1002", "Trần Thị Bình", "Đống Đa", 0],
    ["GH1003", "Lê Minh Châu", "Hà Đông", 1250000],
    ["GH1004", "Phạm Thu Dung", "Cầu Giấy", 89000],
    ["GH1005", "Hoàng Văn Em", "Thanh Xuân", 460000],
]

def make_orders():
    return [order[:] for order in SAMPLE_ORDERS]

def money(amount):
    """Có sẵn. 1250000 -> "1.250.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"

def format_order(order):
    return f"{order[0]} | {order[1]} | {order[2]} | {money(order[3])}"

def total_cod(orders):
    """Trả về bộ (số đơn, tổng tiền thu hộ)."""
    total = 0
    for order in orders:
        total += order[3]
    return len(orders), total


def find_order(orders, code):
    target = str(code).strip().upper()
    comparisons = 0

    for order in orders:
        comparisons += 1
        if order[0].strip().upper() == target:
            return order, comparisons

    return None, comparisons


def add_order(orders, code, name, district, cod_text):
    normalized_code = str(code).strip().upper()
    normalized_name = str(name).strip()
    normalized_district = str(district).strip()
    normalized_cod = str(cod_text).strip()

    if not normalized_code:
        raise ValueError("Mã đơn không được để trống")

    for existing_order in orders:
        if existing_order[0].strip().upper() == normalized_code:
            raise ValueError(f"Mã đơn {normalized_code} đã tồn tại")

    if not normalized_name:
        raise ValueError("Người nhận không được để trống")

    if not normalized_district:
        raise ValueError("Quận không được để trống")

    if not normalized_cod.isdecimal():
        raise ValueError("Tiền thu hộ phải là số nguyên không âm")

    new_order = [normalized_code, normalized_name, normalized_district, int(normalized_cod)]
    orders.append(new_order)
    return new_order

def count_by_district(orders, district):
    target = str(district).strip().casefold()
    count = 0

    for order in orders:
        if order[2].strip().casefold() == target:
            count += 1

    return count