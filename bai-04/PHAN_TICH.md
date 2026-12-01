# PHÂN TÍCH VÀ THIẾT KẾ - HỆ THỐNG BẢNG DOANH SỐ TGDĐ

## 1. Phân tích Input / Output & Xử lý ngoại lệ (Edge Cases)

Cấu trúc mỗi phần tử trong danh sách `staff`: `[ma_nv, ho_ten, doanh_so]` (ví dụ: `["NV01", "Nguyễn Hải", 120]`).

### Chức năng 1: Xem bảng doanh số
* **Input:** Lựa chọn menu phụ (`"1"` hoặc `"2"`).
* **Output (Trường hợp thường):**
  * Chọn `1`: In danh sách nhân viên theo đúng thứ tự lưu trong bảng gốc (`<STT>. <Mã> | <Tên> | <Doanh số> triệu`).
  * Chọn `2`: In danh sách nhân viên xếp hạng doanh số giảm dần; nếu doanh số bằng nhau giữ nguyên thứ tự đứng trước trong bảng gốc.
* **Xử lý bẫy:**
  * *Bảng rỗng (Bẫy 3):* In `Chưa có nhân viên nào.`
  * *Menu phụ sai (Bẫy 4):* Nhập khác `"1"` hoặc `"2"` $\rightarrow$ in `Lựa chọn không hợp lệ.` và quay lại menu chính.

### Chức năng 2: Cập nhật nhân viên
* **Input:**
  * Menu phụ `1` (Cộng doanh số): Mã nhân viên (`str`), số tiền cộng thêm (`int > 0`).
  * Menu phụ `2` (Xóa nhân viên): Mã nhân viên (`str`).
* **Output (Trường hợp thường):**
  * Chọn `1`: Cộng dồn doanh số cho nhân viên tương ứng, in thông báo cập nhật thành công.
  * Chọn `2`: Xóa nhân viên khỏi danh sách gốc, in thông báo đã xóa nhân viên.
* **Xử lý bẫy:**
  * *Mã không tồn tại (Bẫy 2):* In `Không có nhân viên <MÃ>.` (ví dụ `Không có nhân viên NV99.`), giữ nguyên bảng.
  * *Doanh số nhập sai (Bẫy 2):* Không phải số nguyên dương (chữ, số âm, bằng 0, số thập phân) $\rightarrow$ in thông báo lỗi theo quy định (`Doanh số phải là số nguyên dương.`), giữ nguyên bảng.
  * *Menu phụ sai (Bẫy 4):* In `Lựa chọn không hợp lệ.`

### Chức năng 3: Cao nhất và thấp nhất
* **Input:** Danh sách `staff` hiện tại.
* **Output (Trường hợp thường):**
  * Dòng 1: `Cao nhất: <Mã> | <Tên> | <Doanh số> triệu`
  * Dòng 2: `Thấp nhất: <Mã> | <Tên> | <Doanh số> triệu`
* **Xử lý bẫy:**
  * *Doanh số bằng nhau (Bẫy 1):* Chỉ cập nhật `best` khi `doanh_so > best[2]` và cập nhật `worst` khi `doanh_so < worst[2]` (dùng dấu so sánh ngặt `>` và `<`) để luôn giữ người đứng trước.
  * *Bảng rỗng (Bẫy 3):* In `Chưa có nhân viên nào.`

### Chức năng 4: Thống kê
* **Input:** Lựa chọn menu phụ (`"1"` hoặc `"2"`). Nếu chọn `1`, nhập thêm ngưỡng KPI (`int > 0`).
* **Output (Trường hợp thường):**
  * Chọn `1`: In `Đạt KPI <ngưỡng> triệu: <số_đạt>/<tổng_nv> nhân viên.` (điều kiện `doanh_so >= ngưỡng`).
  * Chọn `2`: In `Doanh số trung bình: <giá_trị> triệu.` (làm tròn 1 chữ số thập phân, thay dấu `.` bằng dấu `,`, ví dụ `104,0 triệu`).
* **Xử lý bẫy:**
  * *Bảng rỗng (Bẫy 3):* In `Chưa có nhân viên nào.` ngay khi chọn chức năng (tránh lỗi chia cho 0 khi tính trung bình).
  * *Ngưỡng KPI sai (Bẫy 2):* Không phải số nguyên dương $\rightarrow$ in thông báo lỗi (`Ngưỡng KPI phải là số nguyên dương.`).
  * *Menu phụ sai (Bẫy 4):* In `Lựa chọn không hợp lệ.`

### Chức năng 5: Thoát
* **Input:** Chọn `"5"` ở menu chính.
* **Output:** In `Đã chốt bảng doanh số. Tạm biệt!` và kết thúc vòng lặp chương trình.

---

## 2. Luồng hoạt động chương trình (Mã giả)

```text
KHỞI TẠO staff = make_staff()

LẶP VÔ HẠN:
    IN menu chính (1..5)
    NHẬP choice từ người dùng

    NẾU choice == "1":
        NẾU staff rỗng -> IN "Chưa có nhân viên nào.", TIẾP TỤC vòng lặp
        IN menu phụ (1. Theo thứ tự, 2. Xếp hạng)
        XỬ LÝ lựa chọn (gọi rank_staff nếu chọn 2) và IN bảng

    NẾU choice == "2":
        IN menu phụ (1. Cộng doanh số, 2. Xóa nhân viên)
        NẾU sub == "1":
            NHẬP mã NV, kiểm tra tồn tại -> NHẬP doanh số nguyên dương -> gọi add_sales()
        NẾU sub == "2":
            NHẬP mã NV -> gọi remove_staff()

    NẾU choice == "3":
        NẾU staff rỗng -> IN "Chưa có nhân viên nào.", TIẾP TỤC vòng lặp
        GỌI best, worst = best_and_worst(staff)
        IN "Cao nhất: ..." và "Thấp nhất: ..."

    NẾU choice == "4":
        NẾU staff rỗng -> IN "Chưa có nhân viên nào.", TIẾP TỤC vòng lặp
        IN menu phụ (1. Đạt KPI, 2. Trung bình)
        NẾU sub == "1": NHẬP KPI nguyên dương -> gọi count_kpi() -> IN kết quả
        NẾU sub == "2": gọi average_sales() -> định dạng dấu phẩy -> IN kết quả

    NẾU choice == "5":
        IN "Đã chốt bảng doanh số. Tạm biệt!"
        THOÁT vòng lặp

    NGƯỢC LẠI:
        IN "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."