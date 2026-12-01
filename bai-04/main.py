"""Chương trình giao diện dòng lệnh (CLI) quản lý doanh số TGDĐ Quận 7."""

from doanh_so import (
    add_sales,
    average_sales,
    best_and_worst,
    count_kpi,
    find_staff,
    make_staff,
    ranking,
    remove_staff,
)


def print_staff_table(records):
    """In danh sách nhân viên theo định dạng chuẩn."""
    for idx, emp in enumerate(records, start=1):
        print(f"{idx}. {emp[0]} | {emp[1]} | {emp[2]} triệu")


def handle_view(staff):
    """Xử lý Chức năng 1: Xem bảng doanh số."""
    if not staff:
        print("Chưa có nhân viên nào.")
        return

    print("1. Theo thứ tự trong bảng  2. Xếp hạng doanh số")
    sub_choice = input("Chọn cách xem: ").strip()
    if sub_choice == "1":
        print_staff_table(staff)
    elif sub_choice == "2":
        print_staff_table(ranking(staff))
    else:
        print("Lựa chọn không hợp lệ.")


def handle_update(staff):
    """Xử lý Chức năng 2: Cập nhật nhân viên (cộng doanh số hoặc xóa)."""
    print("1. Cộng doanh số đơn mới  2. Xóa nhân viên nghỉ việc")
    sub_choice = input("Chọn thao tác: ").strip()

    if sub_choice == "1":
        code = input("Mã nhân viên: ").strip()
        if find_staff(staff, code) is None:
            print(f"Lỗi: Không có nhân viên {code.upper()}")
            return
        raw_amount = input("Doanh số cộng thêm (triệu): ")
        try:
            emp = add_sales(staff, code, raw_amount)
            print(f"Đã cập nhật: {emp[0]} | {emp[1]} | {emp[2]} triệu")
        except ValueError as err:
            print(f"Lỗi: {err}")

    elif sub_choice == "2":
        code = input("Mã nhân viên cần xóa: ").strip()
        try:
            removed = remove_staff(staff, code)
            print(f"Đã xóa {removed[0]} - {removed[1]}. Còn {len(staff)} nhân viên.")
        except ValueError as err:
            print(f"Lỗi: {err}")

    else:
        print("Lựa chọn không hợp lệ.")


def handle_best_worst(staff):
    """Xử lý Chức năng 3: Tìm nhân viên doanh số cao nhất và thấp nhất."""
    if not staff:
        print("Chưa có nhân viên nào.")
        return

    best, worst = best_and_worst(staff)
    print(f"Cao nhất: {best[0]} | {best[1]} | {best[2]} triệu")
    print(f"Thấp nhất: {worst[0]} | {worst[1]} | {worst[2]} triệu")


def handle_stats(staff):
    """Xử lý Chức năng 4: Thống kê KPI và doanh số trung bình."""
    if not staff:
        print("Chưa có nhân viên nào.")
        return

    print("1. Số nhân viên đạt KPI  2. Doanh số trung bình")
    sub_choice = input("Chọn thống kê: ").strip()

    if sub_choice == "1":
        raw_kpi = input("Ngưỡng KPI (triệu): ")
        try:
            passed = count_kpi(staff, raw_kpi)
            print(f"Đạt KPI {int(raw_kpi.strip())} triệu: {passed}/{len(staff)} nhân viên.")
        except ValueError as err:
            print(f"Lỗi: {err}")

    elif sub_choice == "2":
        avg = average_sales(staff)
        formatted_avg = f"{avg:.1f}".replace(".", ",")
        print(f"Doanh số trung bình: {formatted_avg} triệu.")

    else:
        print("Lựa chọn không hợp lệ.")


def main():
    """Vòng lặp menu chính của chương trình."""
    staff = make_staff()

    while True:
        print("\n===== TGDĐ QUẬN 7 - DOANH SỐ THÁNG =====")
        print("1. Xem bảng doanh số")
        print("2. Cập nhật nhân viên")
        print("3. Cao nhất và thấp nhất")
        print("4. Thống kê")
        print("5. Thoát")

        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            handle_view(staff)
        elif choice == "2":
            handle_update(staff)
        elif choice == "3":
            handle_best_worst(staff)
        elif choice == "4":
            handle_stats(staff)
        elif choice == "5":
            print("Đã chốt bảng doanh số. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()