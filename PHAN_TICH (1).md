# Phân tích và thiết kế: dọn đơn Pharmacity

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **1. Xem danh sách đơn** | `choice`: `"1"` (`str`) | In danh sách từng đơn theo thứ tự hiện tại: `<stt>. <ma_don> \| <trang_thai> \| <so_tien>` | **Bẫy 3 (Danh sách rỗng):** Không báo lỗi; in `Danh sách đơn trống.`<br>**Bẫy 1 (Giữ thứ tự):** In đúng thứ tự nhận còn lại sau khi dọn. |
| **2. Nhận đơn** | `choice`: `"2"` (`str`)<br>`ma_don`: chuỗi `PC` + 4 chữ số (`str`)<br>`so_tien`: số nguyên dương (`str` chuyển sang `int`) | Thêm `[ma_don, "MOI", so_tien]` vào cuối danh sách; in `Đã nhận đơn <ma_don>.` | **Bẫy 5 (Mã đơn sai dạng):** Không thêm vào danh sách; in `Mã đơn không hợp lệ.`<br>**Bẫy 5 (Số tiền không phải số nguyên dương):** Không thêm vào danh sách; in `Số tiền không hợp lệ.` |
| **3. Hủy đơn** | `choice`: `"3"` (`str`)<br>`ma_don`: mã đơn cần hủy (`str`, không phân biệt hoa/thường) | Chuyển toàn bộ đơn trùng mã đang `"MOI"` sang `"HUY"`; in `Đã hủy <k> đơn.` | **Bẫy 5 (Mã đơn sai dạng):** In `Mã đơn không hợp lệ.`<br>**Bẫy 5 (Mã không tồn tại hoặc đã hủy hết):** Không lỗi; in `Đã hủy 0 đơn.` |
| **4.1. Bỏ đơn hủy** | `choice`: `"4"` (`str`)<br>`sub_choice`: `"1"` (`str`) | Dồn đơn `"MOI"` lên đầu, xóa phần dư; in `Đã bỏ <k> đơn hủy. Còn <n> đơn.` | **Bẫy 1 (Giữ thứ tự):** Các đơn `"MOI"` giữ nguyên thứ tự nhận ban đầu.<br>**Bẫy 3 (Danh sách rỗng / 1 đơn):** Không lỗi; in `Đã bỏ 0 đơn hủy. Còn 0 đơn.` (hoặc `Đã bỏ 1 đơn hủy. Còn 0 đơn.` / `Đã bỏ 0 đơn hủy. Còn 1 đơn.`).<br>**Bẫy 4 (200.000 đơn):** Xử lý xong trong < 2 giây. |
| **4.2. Gộp đơn trùng liền nhau** | `choice`: `"4"` (`str`)<br>`sub_choice`: `"2"` (`str`) | Giữ đơn đầu của mỗi nhóm trùng mã kề nhau; in `Đã gộp <k> đơn trùng. Còn <n> đơn.` | **Bẫy 2 (Chỉ gộp đơn liền nhau):** Nhóm `A, B, A` không gộp; in `Đã gộp 0 đơn trùng. Còn 3 đơn.`<br>**Bẫy 3 (Danh sách rỗng / 1 đơn):** Không lỗi; in `Đã gộp 0 đơn trùng. Còn 0 đơn.` (hoặc `Còn 1 đơn.`). |
| **4.3. Đảo thứ tự** | `choice`: `"4"` (`str`)<br>`sub_choice`: `"3"` (`str`) | Hoán đổi tại chỗ bằng hai chỉ số đầu – cuối; in `Đã đảo thứ tự danh sách.` | **Bẫy 3 (Danh sách rỗng / 1 đơn):** Không lỗi, danh sách giữ nguyên; vẫn in `Đã đảo thứ tự danh sách.` |
| **5. Thoát & Điều hướng menu** | `choice`: `"5"` (`str`) hoặc chuỗi bất kỳ ở menu chính / menu phụ | Khi nhập `"5"`: in `Tạm biệt!` và kết thúc chương trình. | **Bẫy 5 (Nhập sai menu chính):** In `Lựa chọn chức năng không hợp lệ.` và lặp lại menu.<br>**Bẫy 5 (Nhập sai menu phụ):** In `Lựa chọn thao tác không hợp lệ.` và quay lại menu chính. |

## 2. Luồng chương trình

1. **Khởi tạo:** Gọi `orders = make_orders()` để nạp 9 đơn mẫu ban đầu.
2. **Vòng lặp menu chính:**
   * Lượt đầu in tiêu đề `===== PHARMACITY - ĐƠN ONLINE TRONG NGÀY =====` cùng 5 chức năng; các lượt sau in `[menu chính]`.
   * Đọc lựa chọn `choice = input("Chọn chức năng (1-5): ").strip()`.
   * **Nếu `choice == "1"`:** Kiểm tra nếu `orders` rỗng thì in thông báo trống, ngược lại duyệt in từng đơn theo thứ tự.
   * **Nếu `choice == "2"`:** Đọc `ma_don`, kiểm tra định dạng `^PC\d{4}$`. Nếu hợp lệ, đọc tiếp `so_tien`, kiểm tra số nguyên dương (`> 0`). Hợp lệ cả hai thì thêm đơn `"MOI"` vào `orders`; sai ở bước nào thì báo lỗi bước đó và quay lại vòng lặp.
   * **Nếu `choice == "3"`:** Đọc `ma_don`, kiểm tra định dạng `^PC\d{4}$`. Nếu hợp lệ, duyệt một lượt qua `orders`, đổi các đơn khớp mã từ `"MOI"` sang `"HUY"` và in số lượng đã hủy.
   * **Nếu `choice == "4"`:** In menu phụ (`1. Bỏ đơn hủy  2. Gộp đơn trùng liền nhau  3. Đảo thứ tự`), đọc `sub_choice`:
     * `"1"` -> gọi `drop_cancelled(orders)` (gọi `compact(orders)` dồn đơn `"MOI"` về `[0..k-1]`, sau đó `del orders[k:]`).
     * `"2"` -> gọi `merge_duplicates(orders)` (dùng con trỏ ghi `w` giữ lại phần tử khác mã với `orders[w-1]`, sau đó `del orders[w:]`).
     * `"3"` -> gọi `reverse_in_place(orders)` (dùng hai con trỏ `left = 0`, `right = len(orders) - 1` hoán đổi vào giữa).
     * Khác `"1"`, `"2"`, `"3"` -> in thông báo thao tác không hợp lệ.
   * **Nếu `choice == "5"`:** Thoát vòng lặp và kết thúc chương trình.
   * **Trường hợp khác:** In `Lựa chọn chức năng không hợp lệ.` và tiếp tục vòng lặp.

## 3. Chạy tay compact

Với 9 đơn mẫu trong `make_orders()`:
`0: PC1001 (MOI)`, `1: PC1002 (HUY)`, `2: PC1003 (MOI)`, `3: PC1003 (MOI)`, `4: PC1004 (MOI)`, `5: PC1005 (MOI)`, `6: PC1005 (HUY)`, `7: PC1006 (HUY)`, `8: PC1007 (MOI)`.

| Chỉ số đọc | Chỉ số ghi | Danh sách mã sau bước | Số lần gán |
|---|---|---|---|
| `0` | `0 -> 1` | `['PC1001', 'PC1002', 'PC1003', 'PC1003', 'PC1004', 'PC1005', 'PC1005', 'PC1006', 'PC1007']` | `1` |
| `1` | `1` | `['PC1001', 'PC1002', 'PC1003', 'PC1003', 'PC1004', 'PC1005', 'PC1005', 'PC1006', 'PC1007']` | `1` |
| `2` | `1 -> 2` | `['PC1001', 'PC1003', 'PC1003', 'PC1003', 'PC1004', 'PC1005', 'PC1005', 'PC1006', 'PC1007']` | `2` |
| `3` | `2 -> 3` | `['PC1001', 'PC1003', 'PC1003', 'PC1003', 'PC1004', 'PC1005', 'PC1005', 'PC1006', 'PC1007']` | `3` |
| `4` | `3 -> 4` | `['PC1001', 'PC1003', 'PC1003', 'PC1004', 'PC1004', 'PC1005', 'PC1005', 'PC1006', 'PC1007']` | `4` |
| `5` | `4 -> 5` | `['PC1001', 'PC1003', 'PC1003', 'PC1004', 'PC1005', 'PC1005', 'PC1005', 'PC1006', 'PC1007']` | `5` |
| `6` | `5` | `['PC1001', 'PC1003', 'PC1003', 'PC1004', 'PC1005', 'PC1005', 'PC1005', 'PC1006', 'PC1007']` | `5` |
| `7` | `5` | `['PC1001', 'PC1003', 'PC1003', 'PC1004', 'PC1005', 'PC1005', 'PC1005', 'PC1006', 'PC1007']` | `5` |
| `8` | `5 -> 6` | `['PC1001', 'PC1003', 'PC1003', 'PC1004', 'PC1005', 'PC1007', 'PC1005', 'PC1006', 'PC1007']` | `6` |

*(Sau khi `compact` trả về `(6, 6)`, lệnh `del orders[6:]` cắt bỏ 3 phần tử thừa ở cuối, danh sách còn lại `['PC1001', 'PC1003', 'PC1003', 'PC1004', 'PC1005', 'PC1007']`.)*

## 4. remove trong vòng lặp và dồn tại chỗ

| Cách | Số phần tử bị dịch | Big-O |
|---|---|---|
| remove trong vòng lặp | Mỗi lần gọi `remove()`, toàn bộ phần tử đứng sau vị trí bị xóa phải dịch sang trái 1 ô. Nếu xóa $m$ đơn hủy trên tổng $n$ đơn (ví dụ $m = n/2$), tổng số phần tử bị dịch lên tới $\approx \frac{m(n - m)}{2} \approx \frac{n^2}{8}$ đến $\frac{n^2}{2}$ (với $200.000$ đơn là hàng tỷ phép dịch). | $O(n^2)$ |
| Dồn tại chỗ | Không dịch từng phần tử qua nhiều bước trung gian; mỗi đơn `"MOI"` chỉ được gán trực tiếp 1 lần vào đúng vị trí đích `write_idx` (tối đa $n$ phép gán tham chiếu). | $O(n)$ |

**Vì sao `del orders[k:]` ở cuối chỉ chạy một lần là chấp nhận được?**
* Khi `compact` hoàn tất, toàn bộ $k$ đơn hợp lệ đã nằm liên tục ở đầu danh sách từ chỉ số `0` đến `k - 1`, còn phần thừa nằm gọn ở cuối danh sách từ `k` đến `n - 1`.
* Lệnh `del orders[k:]` cắt bỏ toàn bộ đoạn đuôi này trong **một lần duy nhất** (chi phí tuyến tính $O(n - k)$ để giải phóng tham chiếu phần đuôi, không có phần tử nào phía sau phải dịch chuyển), nên tổng độ phức tạp của cả hàm `drop_cancelled` vẫn giữ nguyên là $O(n) + O(n - k) = O(n)$.