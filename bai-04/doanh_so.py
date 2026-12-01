"""Module xử lý nghiệp vụ Bảng doanh số nhân viên Thế Giới Di Động."""


def make_staff():
    """Trả về bản sao danh sách 5 nhân viên mẫu từ NV01 đến NV05."""
    return [
        ["NV01", "Nguyễn Hải", 120],
        ["NV02", "Trần Mai", 95],
        ["NV03", "Lê Phong", 150],
        ["NV04", "Phạm Quỳnh", 95],
        ["NV05", "Đỗ Khoa", 60],
    ]


def _parse_positive_int(value, error_msg):
    """Chuyển đổi và kiểm tra số nguyên dương từ cả int lẫn str."""
    if isinstance(value, bool):
        raise ValueError(error_msg)
    if isinstance(value, int):
        if value <= 0:
            raise ValueError(error_msg)
        return value
    if isinstance(value, str):
        text = value.strip()
        if not text.isdigit():
            raise ValueError(error_msg)
        num = int(text)
        if num <= 0:
            raise ValueError(error_msg)
        return num
    raise ValueError(error_msg)


def find_staff(staff, code):
    """Tìm và trả về bản ghi nhân viên theo mã (không phân biệt hoa thường), không thấy trả về None."""
    target = code.strip().upper()
    for emp in staff:
        if emp[0].upper() == target:
            return emp
    return None


def ranking(staff):
    """Trả về danh sách mới xếp hạng doanh số giảm dần; bằng nhau giữ thứ tự bảng gốc."""
    return sorted(staff, key=lambda emp: emp[2], reverse=True)


def add_sales(staff, code, amount):
    """Cộng thêm doanh số (số nguyên dương) cho nhân viên có mã code."""
    clean_code = code.strip().upper()
    emp = find_staff(staff, clean_code)
    if emp is None:
        raise ValueError(f"Không có nhân viên {clean_code}")
    valid_amount = _parse_positive_int(amount, "Doanh số phải là số nguyên dương")
    emp[2] += valid_amount
    return emp


def remove_staff(staff, code):
    """Xóa nhân viên có mã code khỏi danh sách gốc và trả về bản ghi đã xóa."""
    clean_code = code.strip().upper()
    for idx, emp in enumerate(staff):
        if emp[0].upper() == clean_code:
            return staff.pop(idx)
    raise ValueError(f"Không có nhân viên {clean_code}")


def best_and_worst(staff):
    """Tìm đồng thời nhân viên doanh số cao nhất và thấp nhất trong 1 lượt duyệt."""
    if not staff:
        return None, None
    best = staff[0]
    worst = staff[0]
    for emp in staff[1:]:
        if emp[2] > best[2]:
            best = emp
        if emp[2] < worst[2]:
            worst = emp
    return best, worst


def count_kpi(staff, target):
    """Đếm số nhân viên có doanh số >= ngưỡng KPI (số nguyên dương)."""
    valid_target = _parse_positive_int(target, "Ngưỡng KPI phải là số nguyên dương")
    count = 0
    for emp in staff:
        if emp[2] >= valid_target:
            count += 1
    return count


def average_sales(staff):
    """Tính doanh số trung bình của danh sách nhân viên; trả về None nếu danh sách rỗng."""
    if not staff:
        return None
    total = 0
    for emp in staff:
        total += emp[2]
    return total / len(staff)