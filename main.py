"""Chương trình menu dòng lệnh thứ tự lên máy bay Vietjet Air. Chạy: python main.py"""
from len_may_bay import make_passengers, check_in, boarding_order, board


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETJET AIR - THỨ TỰ LÊN MÁY BAY =====")
    print("1. Xem thứ tự lên máy bay")
    print("2. Check-in hành khách")
    print("3. Mời khách lên máy bay")
    print("4. Thoát")


def view_boarding_order(passengers):
    """Xử lý chức năng 1: in thứ tự lên máy bay trên bản chép."""
    if not passengers:
        print("Không còn khách chờ")
        return

    ordered = boarding_order(passengers)
    for index, passenger in enumerate(ordered, start=1):
        print(f"{index}. {passenger[0]} | {passenger[1]} | ghế {passenger[2]}")


def handle_check_in(passengers):
    """Xử lý chức năng 2: nhập thông tin và check-in hành khách mới."""
    ticket = input("Mã vé: ")
    group = input("Nhóm (Hỗ trợ đặc biệt / SkyBoss / Thường): ")
    seat = input("Ghế: ")

    try:
        added_ticket = check_in(passengers, ticket, group, seat)
        print(f"Đã check-in {added_ticket}")
    except ValueError as error:
        print(f"Lỗi: {error}")


def handle_board(passengers):
    """Xử lý chức năng 3: mời k khách đầu danh sách lên máy bay."""
    if not passengers:
        print("Không còn khách chờ")
        return

    k_text = input(f"Số khách muốn mời (1-{len(passengers)}): ")
    try:
        boarded_tickets = board(passengers, k_text)
        print(f"Mời lên máy bay: {', '.join(boarded_tickets)}")
    except ValueError as error:
        print(f"Lỗi: {error}")


def main():
    """Vòng lặp menu; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    passengers = make_passengers()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            view_boarding_order(passengers)
        elif choice == "2":
            handle_check_in(passengers)
        elif choice == "3":
            handle_board(passengers)
        elif choice == "4":
            print(f"Còn {len(passengers)} khách chờ. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
