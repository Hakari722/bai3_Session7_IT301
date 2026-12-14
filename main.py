"""Chương trình menu dòng lệnh đơn thuốc online Pharmacity. Chạy: python main.py"""
from don_thuoc import make_orders, money, add_order, cancel_order, drop_cancelled, merge_duplicates, reverse_in_place


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== PHARMACITY - ĐƠN ONLINE TRONG NGÀY =====")
    print("1. Xem danh sách đơn")
    print("2. Nhận đơn")
    print("3. Hủy đơn")
    print("4. Dọn danh sách")
    print("5. Thoát")


def show_orders(orders):
    """Chức năng 1: "<i>. <mã> | <trạng thái> | <tiền>" từng đơn, rồi "Tổng: <n> đơn"; rỗng in "Chưa có đơn nào."."""
    if not orders:
        print("Chưa có đơn nào.")
        return

    for idx, don in enumerate(orders, start=1):
        print(f"{idx}. {don[0]} | {don[1]} | {money(don[2])}")
    print(f"Tổng: {len(orders)} đơn")


def clean_menu(orders):
    """Chức năng 4, menu phụ: 1 bỏ đơn hủy, 2 gộp đơn trùng liền nhau, 3 đảo thứ tự (mới nhất lên đầu)."""
    print("1. Bỏ đơn hủy  2. Gộp đơn trùng liền nhau  3. Đảo thứ tự")
    thao_tac = input("Chọn thao tác: ").strip()

    if thao_tac == "1":
        so_bo = drop_cancelled(orders)
        print(f"Đã bỏ {so_bo} đơn hủy. Còn {len(orders)} đơn.")
    elif thao_tac == "2":
        so_gop = merge_duplicates(orders)
        print(f"Đã gộp {so_gop} đơn trùng. Còn {len(orders)} đơn.")
    elif thao_tac == "3":
        reverse_in_place(orders)
        print("Đã đảo thứ tự danh sách.")
    else:
        print("Lỗi: Lựa chọn thao tác không hợp lệ.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    orders = make_orders()

    while True:
        show_menu()
        lua_chon = input("Chọn chức năng (1-5): ").strip()

        if lua_chon == "1":
            show_orders(orders)
        elif lua_chon == "2":
            ma_don = input("Mã đơn: ")
            so_tien = input("Số tiền: ")
            try:
                add_order(orders, ma_don, so_tien)
                print("Đã nhận đơn.")
            except ValueError as loi:
                print(f"Lỗi: {loi}")
        elif lua_chon == "3":
            ma_don = input("Mã đơn: ")
            try:
                so_huy = cancel_order(orders, ma_don)
                print(f"Đã hủy {so_huy} đơn.")
            except ValueError as loi:
                print(f"Lỗi: {loi}")
        elif lua_chon == "4":
            clean_menu(orders)
        elif lua_chon == "5":
            print("Tạm biệt!")
            break
        else:
            print("Lỗi: Lựa chọn chức năng không hợp lệ.")


if __name__ == "__main__":
    main()