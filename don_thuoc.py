"""Nghiệp vụ danh sách đơn đặt thuốc online trong ngày của Pharmacity.

Mỗi đơn là một list [mã đơn, trạng thái "MOI" hoặc "HUY", số tiền]. Các thao tác dọn danh sách làm TẠI CHỖ
(sửa chính list, không tạo list mới), trong MỘT lượt duyệt, không gọi pop/remove/insert trong vòng lặp.
"""

SAMPLE = [
    ["PC1001", "MOI", 120000], ["PC1002", "HUY", 45000], ["PC1003", "MOI", 89000], ["PC1003", "MOI", 89000],
    ["PC1004", "HUY", 230000], ["PC1005", "MOI", 56000], ["PC1005", "MOI", 56000], ["PC1005", "MOI", 56000], ["PC1006", "MOI", 310000],
]


def make_orders():
    """Có sẵn. Trả về bản sao danh sách mẫu (có đơn hủy và đơn bị gửi trùng liền nhau)."""
    return [o[:] for o in SAMPLE]


def money(amount):
    """Có sẵn. 120000 -> "120.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def _chuan_hoa_ma(code):
    """Chuẩn hóa mã đơn về dạng chữ in hoa không khoảng trắng hai đầu."""
    if not isinstance(code, str):
        return ""
    return code.strip().upper()


def _la_ma_hop_le(code):
    """Kiểm tra mã đơn có đúng dạng PC + 4 chữ số hay không."""
    chuan = _chuan_hoa_ma(code)
    return len(chuan) == 6 and chuan.startswith("PC") and chuan[2:].isdigit()


def add_order(orders, code, amount_text):
    """Thêm đơn mới trạng thái "MOI" vào cuối. Lỗi: "Mã đơn phải có dạng PC và 4 chữ số", "Số tiền phải là số nguyên dương"."""
    chuan = _chuan_hoa_ma(code)
    if not _la_ma_hop_le(chuan):
        raise ValueError("Mã đơn phải có dạng PC và 4 chữ số")

    if isinstance(amount_text, bool):
        raise ValueError("Số tiền phải là số nguyên dương")

    if isinstance(amount_text, int):
        so_tien = amount_text
    elif isinstance(amount_text, str):
        chuoi_tien = amount_text.strip()
        if not chuoi_tien.isdigit():
            raise ValueError("Số tiền phải là số nguyên dương")
        so_tien = int(chuoi_tien)
    else:
        raise ValueError("Số tiền phải là số nguyên dương")

    if so_tien <= 0:
        raise ValueError("Số tiền phải là số nguyên dương")

    orders.append([chuan, "MOI", so_tien])


def cancel_order(orders, code):
    """Chuyển mọi đơn có mã code đang "MOI" sang "HUY", trả về số đơn đã hủy; không có đơn nào để hủy báo
    ValueError("Không có đơn <MÃ> đang chờ")."""
    chuan = _chuan_hoa_ma(code)
    so_da_huy = 0

    for don in orders:
        if don[0] == chuan and don[1] == "MOI":
            don[1] = "HUY"
            so_da_huy += 1

    if so_da_huy == 0:
        raise ValueError(f"Không có đơn {chuan} đang chờ")

    return so_da_huy


def compact(orders):
    """Dồn các đơn "MOI" lên đầu, giữ nguyên thứ tự giữa chúng; các đơn "HUY" về cuối (thứ tự giữa chúng không quan trọng).
    Tại chỗ, một lượt. Trả về bộ (số đơn "MOI", số lần gán phần tử vào list)."""
    n = len(orders)
    ghi = 0
    so_lan_gan = 0
    cac_don_huy = []

    for doc in range(n):
        if orders[doc][1] == "MOI":
            orders[ghi] = orders[doc]
            ghi += 1
            so_lan_gan += 1
        else:
            cac_don_huy.append(orders[doc])

    so_don_moi = ghi
    for don_huy in cac_don_huy:
        orders[ghi] = don_huy
        ghi += 1
        so_lan_gan += 1

    return so_don_moi, so_lan_gan


def drop_cancelled(orders):
    """Bỏ mọi đơn "HUY" khỏi danh sách (tại chỗ: dồn rồi cắt phần đuôi một lần), trả về số đơn đã bỏ."""
    so_ban_dau = len(orders)
    so_don_moi, _ = compact(orders)
    del orders[so_don_moi:]
    return so_ban_dau - so_don_moi


def merge_duplicates(orders):
    """Gộp các đơn liền nhau có cùng mã (hệ thống gửi trùng): giữ đơn đầu tiên của mỗi nhóm liền nhau. Tại chỗ, một lượt.
    Trả về số đơn đã bỏ."""
    so_ban_dau = len(orders)
    if so_ban_dau == 0:
        return 0

    ghi = 1
    for doc in range(1, so_ban_dau):
        if orders[doc][0] != orders[ghi - 1][0]:
            orders[ghi] = orders[doc]
            ghi += 1

    del orders[ghi:]
    return so_ban_dau - ghi


def reverse_in_place(orders):
    """Đảo ngược thứ tự danh sách tại chỗ bằng hai chỉ số đi từ hai đầu vào giữa; không dùng reverse(), [::-1], reversed()."""
    trai = 0
    phai = len(orders) - 1
    while trai < phai:
        orders[trai], orders[phai] = orders[phai], orders[trai]
        trai += 1
        phai -= 1