"""Chương trình giao diện dòng lệnh (CLI) quản lý nhật ký quẹt thẻ Viettel Tower."""

from quet_the import (
    add_swipe,
    benchmark,
    busiest_hour,
    count_card,
    format_time,
    latest,
    make_logs,
)


def parse_positive_int(raw_text):
    """Chuyển chuỗi nhập vào thành số nguyên dương; trả về None nếu không hợp lệ."""
    text = raw_text.strip()
    if not text.isdigit():
        return None
    value = int(text)
    return value if value > 0 else None


def handle_latest(logs):
    """Xử lý Chức năng 1: Xem k lượt quẹt gần nhất."""
    raw_k = input("Số lượt cần xem: ")
    k = parse_positive_int(raw_k)
    if k is None:
        print("Lỗi: Số lượt phải là số nguyên dương")
        return

    recent_logs = latest(logs, k)
    if not recent_logs:
        print("Chưa có lượt quẹt nào.")
        return

    for idx, (card_id, minutes) in enumerate(recent_logs, start=1):
        print(f"{idx}. {format_time(minutes)} | {card_id}")


def handle_add_swipe(logs):
    """Xử lý Chức năng 2: Ghi lượt quẹt mới."""
    card_id = input("Mã thẻ: ")
    time_str = input("Giờ quẹt (HH:MM): ")
    try:
        record = add_swipe(logs, card_id, time_str)
        print(f"Đã ghi lượt {record[0]} lúc {format_time(record[1])}. Tổng {len(logs)} lượt.")
    except ValueError as err:
        print(f"Lỗi: {err}")


def handle_lookup(logs):
    """Xử lý Chức năng 3: Tra cứu số lượt của thẻ hoặc giờ đông nhất."""
    print("1. Số lượt của một thẻ  2. Giờ đông nhất")
    sub_choice = input("Chọn tra cứu: ").strip()

    if sub_choice == "1":
        card_id = input("Mã thẻ: ").strip().upper()
        total = count_card(logs, card_id)
        print(f"Thẻ {card_id} quẹt {total} lượt.")

    elif sub_choice == "2":
        hour, total = busiest_hour(logs)
        if hour is None:
            print("Chưa có lượt quẹt nào.")
        else:
            print(f"Giờ đông nhất: {hour:02d}:00-{hour:02d}:59 với {total} lượt.")

    else:
        print("Lựa chọn không hợp lệ.")


def handle_benchmark():
    """Xử lý Chức năng 4: Đo hiệu năng theo kích thước dữ liệu."""
    rows = benchmark((20000, 40000, 80000), number=1)
    print("n | đếm lượt một thẻ (ms) | giờ đông nhất (ms)")
    prev_count = None
    prev_busiest = None
    for n, ms_count, ms_busiest in rows:
        if prev_count is None:
            print(f"{n} | {ms_count:.2f} | {ms_busiest:.2f}")
        else:
            ratio_c = ms_count / prev_count
            ratio_b = ms_busiest / prev_busiest
            print(f"{n} | {ms_count:.2f} (x{ratio_c:.1f}) | {ms_busiest:.2f} (x{ratio_b:.1f})")
        prev_count = ms_count
        prev_busiest = ms_busiest


def main():
    """Vòng lặp menu chính của chương trình."""
    logs = make_logs()

    while True:
        print("\n===== VIETTEL TOWER - NHẬT KÝ QUẸT THẺ =====")
        print("1. Xem các lượt quẹt gần nhất")
        print("2. Ghi lượt quẹt mới")
        print("3. Tra cứu")
        print("4. Đo hiệu năng")
        print("5. Thoát")

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            handle_latest(logs)
        elif choice == "2":
            handle_add_swipe(logs)
        elif choice == "3":
            handle_lookup(logs)
        elif choice == "4":
            handle_benchmark()
        elif choice == "5":
            print("Đã lưu nhật ký. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()