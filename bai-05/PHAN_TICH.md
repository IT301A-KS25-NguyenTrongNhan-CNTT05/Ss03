# PHÂN TÍCH VÀ THIẾT KẾ - HỆ THỐNG NHẬT KÝ QUẸT THẺ VIETTEL TOWER

## 1. Phân tích Input / Output & Xử lý ngoại lệ (Edge Cases)

Cấu trúc mỗi bản ghi trong danh sách `logs`: `[ma_the, so_phut]` (ví dụ `["VT1024", 485]` tương ứng `08:05`).

### Chức năng 1: Xem các lượt quẹt gần nhất
* **Input:** Số lượng lượt cần xem `k` (`int > 0`).
* **Output (Trường hợp thường):** In `k` lượt mới nhất theo thứ tự ngược từ cuối danh sách lên, định dạng `<i>. <HH:MM> | <mã thẻ>`. Không làm thay đổi danh sách `logs` gốc.
* **Xử lý bẫy:**
  * *`k` không phải số nguyên dương (Bẫy 3):* Nhập `0`, số âm, chữ $\rightarrow$ in `Lỗi: Số lượt phải là số nguyên dương`.
  * *`k` lớn hơn tổng số lượt hiện có (Bẫy 3):* Tự động giới hạn `min(k, len(logs))` và in toàn bộ danh sách theo thứ tự mới nhất trước.

### Chức năng 2: Ghi lượt quẹt mới
* **Input:** Mã thẻ (`str`), giờ quẹt (`HH:MM`).
* **Output (Trường hợp thường):** Chuẩn hóa mã thẻ in hoa, quy đổi giờ sang số phút, nối bản ghi mới vào cuối `logs` và in `Đã ghi lượt <MÃ> lúc <HH:MM>. Tổng <N> lượt.`.
* **Xử lý bẫy:**
  * *Mã thẻ sai định dạng (Bẫy 3):* Không bắt đầu bằng `VT` kèm đúng 4 chữ số $\rightarrow$ in `Lỗi: Mã thẻ phải gồm VT và 4 chữ số`, giữ nguyên `logs`.
  * *Giờ sai định dạng hoặc vượt biên (Bẫy 1):* Thiếu số 0 đầu (`7:05`), sai ký tự ngăn cách (`08-30`), giờ/phút ngoài `[00:00..23:59]` (`24:00`, `08:60`) $\rightarrow$ in `Lỗi: Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59`.
  * *Giờ lùi so với lượt cuối (Bẫy 2):* Nhỏ hơn `logs[-1][1]` $\rightarrow$ in `Lỗi: Giờ quẹt không được sớm hơn lượt trước (<HH:MM>)`. Nếu bằng giờ lượt cuối vẫn hợp lệ và ghi bình thường.

### Chức năng 3: Tra cứu
* **Input:** Lựa chọn menu phụ (`"1"` hoặc `"2"`). Nếu chọn `1`, nhập thêm mã thẻ.
* **Output (Trường hợp thường):**
  * Chọn `1`: In `Thẻ <MÃ> quẹt <số_lượt> lượt.` (so sánh không phân biệt hoa thường).
  * Chọn `2`: In `Giờ đông nhất: <HH>:00-<HH>:59 với <số_lượt> lượt.`.
* **Xử lý bẫy:**
  * *Giờ đông nhất bằng nhau:* Duyệt khung giờ tăng dần từ `0` đến `23` và chỉ cập nhật khi `hour_counts[hour] > best_count` (dấu lớn hơn ngặt) để luôn giữ giờ sớm hơn.
  * *Menu phụ sai (Bẫy 5):* In `Lựa chọn không hợp lệ.`.

### Chức năng 4: Đo hiệu năng
* **Input:** Kích thước nhật ký giả lập `n = 20.000, 40.000, 80.000`.
* **Output:** Bảng thời gian chạy (ms) của `count_card` và `busiest_hour` kèm hệ số tăng trưởng `(x...)` so với mốc trước đó.

### Chức năng 5: Thoát
* **Input:** Chọn `"5"` ở menu chính.
* **Output:** In `Đã lưu nhật ký. Tạm biệt!` và kết thúc chương trình.

---

## 2. Luồng hoạt động chương trình (Mã giả)

```text
KHỞI TẠO logs = make_logs()

LẶP VÔ HẠN:
    IN menu chính (1..5)
    NHẬP choice từ người dùng

    NẾU choice == "1":
        NHẬP k
        NẾU k không phải nguyên dương -> IN "Lỗi: Số lượt phải là số nguyên dương"
        NGƯỢC LẠI -> GỌI latest(logs, k) -> IN danh sách mới nhất trước

    NẾU choice == "2":
        NHẬP card_id, time_str
        THỬ GỌI add_swipe(logs, card_id, time_str)
            THÀNH CÔNG -> IN "Đã ghi lượt ... Tổng ... lượt."
            BẮT LỖI ValueError -> IN "Lỗi: <thông báo lỗi>"

    NẾU choice == "3":
        IN menu phụ (1. Số lượt thẻ, 2. Giờ đông nhất)
        NẾU sub == "1": NHẬP card_id -> GỌI count_card() -> IN kết quả
        NẾU sub == "2": GỌI busiest_hour() -> IN khung giờ đông nhất
        NGƯỢC LẠI -> IN "Lựa chọn không hợp lệ."

    NẾU choice == "4":
        GỌI benchmark((20000, 40000, 80000)) -> IN bảng thời gian và tỉ lệ

    NẾU choice == "5":
        IN "Đã lưu nhật ký. Tạm biệt!"
        THOÁT vòng lặp

    NGƯỢC LẠI:
        IN "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."