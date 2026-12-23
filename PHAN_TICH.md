# Phân tích và thiết kế: thứ tự lên máy bay Vietjet

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **1. Xem thứ tự lên máy bay** | Lựa chọn menu `"1"` (`str`) | Nếu còn khách: in lần lượt `<stt>. <mã vé> \| <nhóm> \| ghế <ghế>` theo đúng thứ tự 3 khóa (Bẫy 1: nhóm → hàng giảm dần → chữ ghế tăng dần). Danh sách gốc theo thứ tự check-in không bị sửa đổi (Bẫy 5). Nếu không còn ai: in `Không còn khách chờ`. | Không có lỗi nhập liệu (danh sách rỗng hiển thị `Không còn khách chờ`). |
| **2. Check-in hành khách** | `ticket` (`str`, dạng `VJ` + 4 chữ số), `group` (`str`, không phân biệt hoa thường), `seat` (`str`, hàng `1..40` + chữ `A..F`, không phân biệt hoa thường) | Chuẩn hóa dữ liệu (Bẫy 2: `vj1007`, `thường`, `25d` → `["VJ1007", "Thường", "25D"]`), thêm vào cuối danh sách chờ và in `Đã check-in <MÃ VÉ>`. | - Mã vé sai dạng: `Lỗi: Mã vé phải có dạng VJ và 4 chữ số`<br>- Trùng mã vé đã check-in (Bẫy 3): `Lỗi: Hành khách đã check-in: <mã>`<br>- Nhóm không hợp lệ: `Lỗi: Nhóm phải là một trong: Hỗ trợ đặc biệt, SkyBoss, Thường`<br>- Ghế sai định dạng hoặc ngoài `1-40`, `A-F` (`0A`, `41A`, `12G`, `A12`, `12`, rỗng): `Lỗi: Ghế phải gồm hàng 1-40 và chữ A-F, ví dụ 31F`<br>- Ghế đã có người ngồi (Bẫy 3, kể cả viết thường như `31f`): `Lỗi: Ghế <ghế> đã có người` |
| **3. Mời khách lên máy bay** | `k_text` (`str`, số nguyên từ `1` đến `n` là số khách đang chờ) | Lấy `k` khách đứng đầu theo thứ tự lên máy bay, xóa họ khỏi danh sách chờ gốc và in `Mời lên máy bay: <mã 1>, <mã 2>, ...`. Nếu mời hết `n` khách, danh sách chờ trở thành rỗng. | - `k = 0`, `k > n`, số âm hoặc chữ (Bẫy 4): `Lỗi: Số khách phải từ 1 đến <n>` (danh sách chờ không thay đổi)<br>- Khi danh sách đang trống: `Không còn khách chờ` |
| **4. Thoát** | Lựa chọn menu `"4"` (`str`) | In `Còn <n> khách chờ. Tạm biệt!` và kết thúc chương trình. | Nhập lựa chọn menu chính sai (ngoài `1..4`): `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` và quay lại menu chính |

## 2. Luồng chương trình

```text
BẮT ĐẦU
  passengers <- make_passengers()   // Khởi tạo 6 hành khách mẫu theo thứ tự check-in

  LẶP VÔ HẠN:
    In menu chính (1..4)
    choice <- đọc lựa chọn từ bàn phím (bỏ khoảng trắng hai đầu)

    NẾU choice == "1":
      NẾU passengers rỗng:
        In "Không còn khách chờ"
      NGƯỢC LẠI:
        ordered <- boarding_order(passengers)   // Sắp xếp trên bản sao bằng Insertion sort
        VỚI MỖI (stt, khách) trong ordered (stt bắt đầu từ 1):
          In "<stt>. <mã vé> | <nhóm> | ghế <ghế>"

    NGƯỢC LẠI NẾU choice == "2":
      Đọc ticket, group, seat
      THỬ:
        added_ticket <- check_in(passengers, ticket, group, seat)
        In "Đã check-in <added_ticket>"
      BẮT ValueError (error):
        In "Lỗi: <error>"

    NGƯỢC LẠI NẾU choice == "3":
      NẾU passengers rỗng:
        In "Không còn khách chờ"
      NGƯỢC LẠI:
        Đọc k_text
        THỬ:
          boarded <- board(passengers, k_text)
          In "Mời lên máy bay: " + nối boarded bằng ", "
        BẮT ValueError (error):
          In "Lỗi: <error>"

    NGƯỢC LẠI NẾU choice == "4":
      In "Còn <len(passengers)> khách chờ. Tạm biệt!"
      THOÁT VÒNG LẶP

    NGƯỢC LẠI:
      In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4."
KẾT THÚC
```

Tất cả hàm nghiệp vụ nằm trong `len_may_bay.py`, không gọi `input()` hay `print()`, và báo lỗi qua `ValueError` để `main.py` bắt và hiển thị `Lỗi: <thông báo>` mà không dừng chương trình.

## 3. Khóa so sánh ba tiêu chí

Mỗi hành khách có dạng `[mã_vé, nhóm, ghế]`. Yêu cầu xếp theo 3 tiêu chí có chiều khác nhau:
1. **Nhóm ưu tiên (tăng dần theo hạng):** `"Hỗ trợ đặc biệt"` (`0`) → `"SkyBoss"` (`1`) → `"Thường"` (`2`).
2. **Hàng ghế (giảm dần — hàng cuối máy bay lên trước):** hàng `40` trước hàng `31`, hàng `31` trước hàng `12`, hàng `2` trước hàng `1`.
3. **Chữ ghế (tăng dần theo bảng chữ cái):** `A` → `B` → `C` → `D` → `E` → `F` (ví dụ `31A` trước `31F`).

**Cách xử lý tiêu chí hàng giảm dần cùng các tiêu chí tăng dần:**
Ta đổi dấu số hàng ghế thành số âm `-row` và gom 3 tiêu chí thành một bộ (tuple):

```python
boarding_key(passenger) = (rank, -row, letter)
```

- Vì `rank` càng nhỏ ưu tiên càng cao → so sánh tăng dần (`0 < 1 < 2`).
- Vì `row` là số nguyên dương (`1..40`), khi lấy `-row` thì hàng lớn hơn sẽ có giá trị âm nhỏ hơn (ví dụ hàng `31` → `-31`, hàng `12` → `-12`; ta có `-31 < -12`), biến thứ tự **giảm dần của `row`** thành thứ tự **tăng dần của `-row`**.
- `letter` so sánh theo mã ký tự tăng dần (`'A' < 'B' < ... < 'F'`).

Nhờ vậy, ta chỉ cần một phép so sánh tuple chuẩn `boarding_key(a) < boarding_key(b)` theo thứ tự từ điển (so từng thành phần từ trái sang phải):
- Ví dụ 1: `VJ1002` (`SkyBoss`, `2A`) có khóa `(1, -2, 'A')`; `VJ1006` (`SkyBoss`, `1C`) có khóa `(1, -1, 'C')`. Cùng `rank = 1`, `-2 < -1` → `VJ1002` lên trước `VJ1006`.
- Ví dụ 2 (Bẫy 1): `VJ1005` (`Thường`, `31A`) có khóa `(2, -31, 'A')`; `VJ1003` (`Thường`, `31F`) có khóa `(2, -31, 'F')`. Cùng `rank = 2` và `-row = -31`, `'A' < 'F'` → `VJ1005` lên trước `VJ1003`.

## 4. Insertion sort: giải thuật, lưu đồ, chạy tay

### 4.1. Giải thuật từng bước

1. Tạo bản sao độc lập `ordered = [passenger[:] for passenger in passengers]` để giữ nguyên danh sách check-in gốc (Bẫy 5).
2. Xét lần lượt các phần tử từ chỉ số `i = 1` đến `len(ordered) - 1` (coi đoạn `ordered[0..i-1]` đã được sắp xếp):
   - Lưu phần tử cần chèn `current = ordered[i]` và khóa của nó `current_key = boarding_key(current)`.
   - Đặt `j = i - 1`.
   - Trong khi `j >= 0` và `boarding_key(ordered[j]) > current_key`:
     - Dịch phần tử `ordered[j]` sang phải một ô: `ordered[j + 1] = ordered[j]`.
     - Giảm `j = j - 1`.
   - Chèn `current` vào vị trí đúng: `ordered[j + 1] = current`.
3. Trả về `ordered`.

*(Insertion sort đặc biệt phù hợp bài toán vì danh sách hành khách gần như đã xếp sau mỗi lần check-in thêm khách mới, thời gian chạy tiệm cận $O(n)$.)*

### 4.2. Lưu đồ Insertion sort

```mermaid
flowchart TD
    Start(["Bắt đầu boarding_order(passengers)"]) --> Copy["Tạo bản sao ordered<br/>i = 1"]
    Copy --> CondOuter{"i < len(ordered) ?"}
    CondOuter -- "Sai" --> Ret(["Trả về ordered"])
    CondOuter -- "Đúng" --> Pick["current = ordered[i]<br/>current_key = boarding_key(current)<br/>j = i - 1"]
    Pick --> CondWhile{"j >= 0 và<br/>boarding_key(ordered[j]) > current_key ?"}
    CondWhile -- "Đúng" --> Shift["ordered[j + 1] = ordered[j]<br/>j = j - 1"]
    Shift --> CondWhile
    CondWhile -- "Sai" --> Insert["ordered[j + 1] = current<br/>i = i + 1"]
    Insert --> CondOuter
```

### 4.3. Chạy tay trên 6 hành khách mẫu

Danh sách ban đầu (`make_passengers()`) kèm khóa `(rank, -row, letter)`:
- `VJ1001` (`Thường`, `12C`) → `(2, -12, 'C')`
- `VJ1002` (`SkyBoss`, `2A`) → `(1, -2, 'A')`
- `VJ1003` (`Thường`, `31F`) → `(2, -31, 'F')`
- `VJ1004` (`Hỗ trợ đặc biệt`, `18B`) → `(0, -18, 'B')`
- `VJ1005` (`Thường`, `31A`) → `(2, -31, 'A')`
- `VJ1006` (`SkyBoss`, `1C`) → `(1, -1, 'C')`

| Bước (`i`) | Phần tử chèn `current` & khóa | Các phần tử bị dịch sang phải | Danh sách sau khi chèn (đoạn đã xếp in **đậm**) |
|---|---|---|---|
| Ban đầu | — | — | **[VJ1001]**, VJ1002, VJ1003, VJ1004, VJ1005, VJ1006 |
| `i = 1` | `VJ1002` `(1, -2, 'A')` | `VJ1001` `(2, -12, 'C')` > `(1, -2, 'A')` → dịch sang phải | **[VJ1002, VJ1001]**, VJ1003, VJ1004, VJ1005, VJ1006 |
| `i = 2` | `VJ1003` `(2, -31, 'F')` | `VJ1001` `(2, -12, 'C')` > `(2, -31, 'F')` → dịch; gặp `VJ1002` `(1, -2, 'A')` nhỏ hơn → dừng | **[VJ1002, VJ1003, VJ1001]**, VJ1004, VJ1005, VJ1006 |
| `i = 3` | `VJ1004` `(0, -18, 'B')` | `VJ1001`, `VJ1003`, `VJ1002` đều có khóa lớn hơn → dịch cả 3 sang phải | **[VJ1004, VJ1002, VJ1003, VJ1001]**, VJ1005, VJ1006 |
| `i = 4` | `VJ1005` `(2, -31, 'A')` | `VJ1001` `(2, -12, 'C')` → dịch; `VJ1003` `(2, -31, 'F')` (`'F' > 'A'`) → dịch; gặp `VJ1002` `(1, -2, 'A')` → dừng | **[VJ1004, VJ1002, VJ1005, VJ1003, VJ1001]**, VJ1006 |
| `i = 5` | `VJ1006` `(1, -1, 'C')` | `VJ1001`, `VJ1003`, `VJ1005` (đều `rank = 2`) → dịch; gặp `VJ1002` `(1, -2, 'A')` (`-2 < -1`) → dừng | **[VJ1004, VJ1002, VJ1006, VJ1005, VJ1003, VJ1001]** |

**Kết quả cuối cùng:**
1. `VJ1004 | Hỗ trợ đặc biệt | ghế 18B`
2. `VJ1002 | SkyBoss | ghế 2A`
3. `VJ1006 | SkyBoss | ghế 1C`
4. `VJ1005 | Thường | ghế 31A`
5. `VJ1003 | Thường | ghế 31F`
6. `VJ1001 | Thường | ghế 12C`
