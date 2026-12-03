# Phân tích và thiết kế: check-in Vietjet

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 (3 cách xem) | `sub_choice`: `str` (`1`, `2`, `3`); `k`: `str` (nếu chọn `2` hoặc `3`) | Chọn `1`: in toàn bộ `<stt>. <mã> | <tên> | <kg> kg` và dòng `Tổng: <n> hành khách`. Chọn `2`/`3`: in `k` người đầu/cuối (`k > n` in tất cả) | Nhập `k <= 0` hoặc không phải số nguyên: `Lỗi: Số hành khách phải là số nguyên dương`. Menu phụ sai: `Lựa chọn không hợp lệ.` |
| 2 | `code_text`: `str`, `name`: `str`, `kg_text`: `str` | Chèn đúng thứ tự tăng dần theo mã (kể cả đầu/cuối), in `Đã check-in <MÃ> ở vị trí <i>/<n>.` | Sai định dạng mã: `Lỗi: Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số`. Mã đã có: `Lỗi: Mã đặt chỗ <MÃ> đã check-in`. Tên trống: `Lỗi: Họ tên không được để trống`. Hành lý sai/ngoài `0..40`: `Lỗi: Hành lý phải là số nguyên từ 0 đến 40 kg`. Danh sách giữ nguyên |
| 3 (2 cách tìm) | `sub_choice`: `str` (`1`, `2`); `code`: `str` | In `<cách tìm>: <mã> | <tên> | <kg> kg (so sánh <số> mã).` hoặc `<cách tìm>: không có <MÃ> (so sánh <số> mã).` | Sai định dạng mã: `Lỗi: Mã đặt chỗ phải gồm 2 chữ cái và 3 chữ số`. Menu phụ sai: `Lựa chọn không hợp lệ.` |
| 4 | Không cần nhập thêm | `Tổng hành lý: <tổng> kg. Vượt 20 kg: <số người> hành khách.` | Không có (danh sách rỗng trả về `0 kg` và `0 hành khách`) |
| Menu chính, menu phụ | `choice`: `str` (`1..5`); `sub_choice`: `str` | Chọn `5`: in `Đóng quầy check-in. Chúc chuyến bay tốt đẹp!` và dừng chương trình | Menu chính ngoài `1..5`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`. Menu phụ sai: `Lựa chọn không hợp lệ.` |

## 2. Luồng chương trình

1. Khởi tạo `passengers = make_passengers()` (6 hành khách mẫu đã xếp tăng dần theo mã).
2. Lặp vô hạn hiển thị `show_menu()` và đọc `choice`:
   - `1` -> `view_menu(passengers)`: đọc `sub_choice`; nếu `1` in toàn bộ + `Tổng: ...`; nếu `2` hoặc `3` đọc `k`, gọi `parse_count(k)` (bắt `ValueError` nếu sai) rồi in `first_k` hoặc `last_k`; khác thì báo `Lựa chọn không hợp lệ.`.
   - `2` -> `checkin_menu(passengers)`: đọc lần lượt mã đặt chỗ, họ tên, hành lý; gọi `check_in(...)` (kiểm tra hợp lệ trước khi chèn; nếu lỗi `ValueError` in `Lỗi: ...` và giữ nguyên danh sách).
   - `3` -> `find_menu(passengers)`: đọc `sub_choice`; nếu không phải `1` hoặc `2` thì báo `Lựa chọn không hợp lệ.` và quay lại menu chính; nếu đúng thì đọc mã, chuẩn hóa bằng `normalize_code`, gọi `find_linear` hoặc `find_early_stop` rồi in kết quả kèm số lần so sánh.
   - `4` -> `stats_menu(passengers)`: gọi `baggage_stats(passengers)` và in tổng kg cùng số người vượt 20 kg.
   - `5` -> in `Đóng quầy check-in. Chúc chuyến bay tốt đẹp!` và thoát vòng lặp.
   - Khác `1..5` -> in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`.

## 3. Số lần so sánh của hai cách tìm

Trên 6 hành khách mẫu `["AB123", "BK207", "CK310", "DN452", "HV518", "QT609"]`:

| Mã | Tìm tuần tự | Tìm có dừng sớm |
|---|---|---|
| DN452 | 4 | 4 |
| CA000 | 6 | 3 |
| AA000 | 6 | 1 |
| ZZ999 | 6 | 6 |

**Nhận xét và Big-O:**

- **Khi nào dừng sớm có lợi:** Khi **không tìm thấy** mã và mã cần tìm nhỏ hơn phần tử đứng cuối (đặc biệt nằm gần đầu danh sách như `AA000` chỉ tốn 1 lần so sánh thay vì 6, hay `CA000` chỉ tốn 3 thay vì 6).
- **Khi nào không có lợi:** Khi **tìm thấy** mã (cả hai cách đều dừng ngay khi gặp kết quả, như `DN452` đều tốn 4 bước) hoặc khi mã không tồn tại nhưng **lớn hơn mọi mã** trong danh sách (`ZZ999` đều tốn 6 bước).
- **Big-O xấu nhất:** Cả `find_linear` và `find_early_stop` đều có độ phức tạp thời gian xấu nhất là `O(n)` (khi không có mã và lớn hơn toàn bộ danh sách, hoặc mã nằm ở cuối).

## 4. Chi phí check-in giữ thứ tự; bộ nhớ phụ của thống kê

- **Chi phí `check_in` giữ thứ tự theo `n`:**
  1. Kiểm tra trùng mã (gọi `find_early_stop`): tốn tối đa `n` bước (`O(n)`).
  2. Tìm vị trí chèn `insert_index` sao cho danh sách giữ tăng dần: duyệt tối đa `n` phần tử (`O(n)`).
  3. Chèn vào list bằng `passengers.insert(insert_index, ...)`: Python phải dịch toàn bộ các phần tử từ `insert_index` đến cuối sang phải 1 vị trí, tốn tối đa `n` bước khi chèn ở đầu (`O(n)`).
  -> Tổng số bước theo `n` là tỉ lệ tuyến tính, độ phức tạp thời gian là `O(n)`.
- **Vì sao chức năng 4 (`baggage_stats`) chỉ cần bộ nhớ phụ `O(1)`:** Hàm chỉ dùng hai biến số nguyên cố định (`total_kg` và `over_limit_count`) để cộng dồn trực tiếp khi duyệt một lượt qua `passengers`, không tạo bất kỳ list hay cấu trúc dữ liệu phụ nào phụ thuộc vào `n`.
