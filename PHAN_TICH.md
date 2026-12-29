# Phân tích và thiết kế: tra cứu kho trang sức PNJ

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem kho | Không nhập thêm | Từng dòng `<vị trí>. <mã> | <tên>` bắt đầu từ `0` | Kho rỗng -> `Kho đang trống.` |
| 2. Tra mã sản phẩm | `code` (str, chuẩn hóa hoa) | `Tìm thấy <MÃ> | <tên> ở vị trí <i> (<k> lần xét)` hoặc `Không có <MÃ> (<k> lần xét)` | Kho rỗng -> `Không có <MÃ> (0 lần xét)`<br>Mã sai dạng -> `Lỗi: Mã sản phẩm phải có dạng PNJ và 4 chữ số` |
| 3. Thêm sản phẩm | `code` (str), `name` (str) | `Đã thêm <MÃ> ở vị trí <i>` (giữ đúng thứ tự tăng dần) | Mã sai -> `Lỗi: Mã sản phẩm phải có dạng PNJ và 4 chữ số`<br>Mã trùng -> `Lỗi: Mã sản phẩm đã có: <MÃ>`<br>Tên rỗng hoặc > 30 ký tự -> `Lỗi: Tên sản phẩm phải có từ 1 đến 30 ký tự` |
| 4. Thoát | Chọn `4` (str) | `Kho có <n> sản phẩm. Tạm biệt!` và dừng | Chọn ngoài `1-4` -> `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

## 2. Luồng chương trình

1. Khởi tạo `items = make_stock()`.
2. Lặp vô hạn: gọi `show_menu()` và đọc lựa chọn `choice`.
3. Xử lý theo `choice`:
   - `1`: duyệt `items` đánh số từ `0` để in từng sản phẩm.
   - `2`: đọc `code`, chuẩn hóa bằng `check_code`, gọi `find_item(items, clean_code)` và in kết quả kèm số lần xét.
   - `3`: đọc `code` và `name`, gọi `add_item(items, code, name)` để chèn vào đúng vị trí và in vị trí mới.
   - `4`: in số sản phẩm hiện có và thoát vòng lặp.
   - Khác `1-4`: báo lựa chọn không hợp lệ.
4. Bắt `ValueError` ở ngoài khối `if/elif` để in `Lỗi: <thông báo>` mà chương trình không dừng.

## 3. Tìm kiếm nhị phân: giải thuật, lưu đồ, chạy tay

### Giải thuật `find_item(items, code)`
- **B1:** Khởi tạo `lo = 0`, `hi = len(items) - 1`, `steps = 0`.
- **B2:** Nếu `lo > hi`, trả về `(None, steps)`.
- **B3:** Tính `mid = (lo + hi) // 2`, tăng `steps += 1`. Nếu `items[mid][0] == target`, trả về `(mid, steps)`.
- **B4:** Nếu `items[mid][0] < target` thì `lo = mid + 1`, ngược lại `hi = mid - 1`; quay lại **B2**.

### Lưu đồ

```mermaid
flowchart TD
    A([Bắt đầu find_item]) --> B["lo = 0, hi = len(items) - 1, steps = 0"]
    B --> C{"lo <= hi ?"}
    C -- Sai --> D(["Trả về (None, steps)"])
    C -- Đúng --> E["mid = (lo + hi) // 2<br/>steps += 1"]
    E --> F{"items[mid][0] == target ?"}
    F -- Đúng --> G(["Trả về (mid, steps)"])
    F -- Sai --> H{"items[mid][0] < target ?"}
    H -- Đúng --> I["lo = mid + 1"]
    H -- Sai --> J["hi = mid - 1"]
    I --> C
    J --> C
```

### Chạy tay trên 7 mã mẫu (`0..6`: `PNJ1003, 1008, 1012, 1017, 1021, 1026, 1030`)

- **Tra `PNJ1003` (mã đầu):**
  1. `lo=0, hi=6, mid=3` (`PNJ1017` > `PNJ1003`) → `hi = 2`
  2. `lo=0, hi=2, mid=1` (`PNJ1008` > `PNJ1003`) → `hi = 0`
  3. `lo=0, hi=0, mid=0` (`PNJ1003` == `PNJ1003`) → trả `(0, 3)`
- **Tra `PNJ1030` (mã cuối):**
  1. `lo=0, hi=6, mid=3` (`PNJ1017` < `PNJ1030`) → `lo = 4`
  2. `lo=4, hi=6, mid=5` (`PNJ1026` < `PNJ1030`) → `lo = 6`
  3. `lo=6, hi=6, mid=6` (`PNJ1030` == `PNJ1030`) → trả `(6, 3)`
- **Tra `PNJ1020` (không có):**
  1. `lo=0, hi=6, mid=3` (`PNJ1017` < `PNJ1020`) → `lo = 4`
  2. `lo=4, hi=6, mid=5` (`PNJ1026` > `PNJ1020`) → `hi = 4`
  3. `lo=4, hi=4, mid=4` (`PNJ1021` > `PNJ1020`) → `hi = 3`
  Lúc này `lo = 4 > hi = 3` → dừng, trả `(None, 3)`.

## 4. Vì sao `lo <= hi`; vì sao vòng lặp dừng

- Khi tìm kiếm trên đoạn đóng `[lo, hi]`, trường hợp `lo == hi` vẫn còn **1 phần tử** cần kiểm tra. Nếu viết `while lo < hi`, khi tra `PNJ1003` ở vòng 3 có `lo = 0, hi = 0`, điều kiện `0 < 0` sai nên vòng lặp thoát sớm mà **bỏ sót vị trí `0`** (tương tự với `PNJ1030` tại `6 == 6`).
- Vòng lặp luôn dừng vì mỗi lần không khớp `items[mid]`, hàm loại bỏ hẳn `mid` bằng `lo = mid + 1` hoặc `hi = mid - 1`, làm độ dài đoạn `hi - lo + 1` giảm đi ít nhất 1 sau mỗi lượt cho tới khi `lo > hi`.

## 5. Số lần xét nhiều nhất và Big-O

- Với `n` mã, mỗi lần xét giảm kích thước đoạn đi ít nhất một nửa, nên số lần xét tối đa là $\lfloor \log_2 n \rfloor + 1$ (với `9.000` mã là `14` lần xét vì $2^{13} = 8192 < 9000 < 16384 = 2^{14}$).
- **Tra cứu (`find_item`):** thời gian $O(\log n)$, bộ nhớ phụ $O(1)$.
- **Thêm sản phẩm (`add_item`):** tìm vị trí chèn bằng nhị phân tốn $O(\log n)$, nhưng `items.insert(idx, ...)` phải dịch các phần tử phía sau sang phải nên tổng thời gian là $O(n)$, bộ nhớ phụ $O(1)$.
