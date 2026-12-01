"""Module xử lý nghiệp vụ Hệ thống nhật ký quẹt thẻ tòa nhà Viettel Tower."""

import timeit


def make_logs():
    """Trả về bản sao 8 lượt quẹt mẫu từ 07:50 đến 13:30."""
    return [
        ["VT1024", 470],  # 07:50
        ["VT2048", 485],  # 08:05
        ["VT1024", 510],  # 08:30
        ["VT3001", 535],  # 08:55
        ["VT2048", 555],  # 09:15
        ["VT1024", 720],  # 12:00
        ["VT3001", 725],  # 12:05
        ["VT4096", 810],  # 13:30
    ]


def make_big_logs(n):
    """Tạo nhật ký giả lập gồm n lượt quẹt xếp theo thứ tự thời gian."""
    return [[f"VT{1000 + k % 500}", k * 1440 // n] for k in range(n)]


def format_time(minutes):
    """Đổi số phút từ 00:00 sang chuỗi định dạng HH:MM."""
    hour = minutes // 60
    minute = minutes % 60
    return f"{hour:02d}:{minute:02d}"


def parse_time(time_str):
    """Chuyển chuỗi HH:MM (00:00 đến 23:59) thành số phút từ 00:00."""
    err_msg = "Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59"
    if not isinstance(time_str, str):
        raise ValueError(err_msg)
    text = time_str.strip()
    if len(text) != 5 or text[2] != ":":
        raise ValueError(err_msg)
    hh_str, mm_str = text[:2], text[3:]
    if not (hh_str.isdigit() and mm_str.isdigit()):
        raise ValueError(err_msg)
    hour = int(hh_str)
    minute = int(mm_str)
    if not (0 <= hour <= 23 and 0 <= minute <= 59):
        raise ValueError(err_msg)
    return hour * 60 + minute


def latest(logs, k):
    """Trả về k lượt quẹt mới nhất trước (không làm thay đổi nhật ký gốc)."""
    if isinstance(k, bool) or not isinstance(k, int) or k <= 0:
        raise ValueError("Số lượt phải là số nguyên dương")
    if not logs:
        return []
    count = min(k, len(logs))
    return [logs[-i][:] for i in range(1, count + 1)]


def add_swipe(logs, card_id, time_str):
    """Kiểm tra mã thẻ và giờ quẹt rồi thêm lượt mới vào cuối nhật ký."""
    if not isinstance(card_id, str):
        raise ValueError("Mã thẻ phải gồm VT và 4 chữ số")
    clean_card = card_id.strip().upper()
    if len(clean_card) != 6 or not clean_card.startswith("VT") or not clean_card[2:].isdigit():
        raise ValueError("Mã thẻ phải gồm VT và 4 chữ số")

    minutes = parse_time(time_str)
    if logs and minutes < logs[-1][1]:
        last_time = format_time(logs[-1][1])
        raise ValueError(f"Giờ quẹt không được sớm hơn lượt trước ({last_time})")

    record = [clean_card, minutes]
    logs.append(record)
    return record


def count_card(logs, card_id):
    """Đếm số lượt quẹt của một mã thẻ (không phân biệt hoa thường)."""
    target = card_id.strip().upper()
    count = 0
    for item in logs:
        if item[0].upper() == target:
            count += 1
    return count


def busiest_hour(logs):
    """Tìm khung giờ (0..23) có nhiều lượt quẹt nhất; bằng nhau chọn giờ sớm hơn."""
    if not logs:
        return None, 0

    # Mảng đếm cố định 24 khung giờ -> bộ nhớ phụ O(1), không tăng theo số lượt
    hour_counts = [0] * 24
    for _, minutes in logs:
        hour_counts[minutes // 60] += 1

    best_hour = 0
    best_count = hour_counts[0]
    for hour in range(1, 24):
        if hour_counts[hour] > best_count:
            best_hour = hour
            best_count = hour_counts[hour]
    return best_hour, best_count


def benchmark(sizes=(20000, 40000, 80000), number=1):
    """Đo thời gian thực thi (ms) của count_card và busiest_hour trên dữ liệu giả lập."""
    results = []
    for n in sizes:
        sample_logs = make_big_logs(n)
        t_count = timeit.timeit(lambda: count_card(sample_logs, "VT1000"), number=number)
        t_busiest = timeit.timeit(lambda: busiest_hour(sample_logs), number=number)
        ms_count = (t_count / number) * 1000
        ms_busiest = (t_busiest / number) * 1000
        results.append((n, ms_count, ms_busiest))
    return results