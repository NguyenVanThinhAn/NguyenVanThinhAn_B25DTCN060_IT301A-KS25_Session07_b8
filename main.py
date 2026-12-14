"""Chương trình menu dòng lệnh lịch hẹn Vinmec. Chạy: python main.py"""
from lich_hen import make_appointments, book, cancel, clean_v1, clean_v2, benchmark

SIZES = (10000, 20000, 40000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VINMEC - LỊCH HẸN KHÁM =====")
    print("1. Đặt lịch")
    print("2. Hủy lịch")
    print("3. Dọn lịch đã hủy")
    print("4. Xem lịch hẹn")
    print("5. Đo so sánh hai giải pháp")
    print("6. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-6; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    appointments = make_appointments()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()

        if choice == "1":
            name = input("Tên bệnh nhân: ")
            try:
                code = book(appointments, name)
                print(f"Đã đặt {code} cho {name.strip()}.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "2":
            code = input("Mã lịch hẹn: ")
            try:
                cancel(appointments, code)
                print(f"Đã hủy {code.strip().upper()}.")
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            method = input("Chọn giải pháp (1 hoặc 2): ").strip()
            if method == "1":
                removed = clean_v1(appointments)
                print(f"Đã dọn {removed} lịch hủy. Còn {len(appointments)} lịch hẹn.")
            elif method == "2":
                removed = clean_v2(appointments)
                print(f"Đã dọn {removed} lịch hủy. Còn {len(appointments)} lịch hẹn.")
            else:
                print("Lựa chọn không hợp lệ.")
        elif choice == "4":
            if not appointments:
                print("Chưa có lịch hẹn nào.")
            else:
                for item in appointments:
                    print(f"{item[0]} | {item[1]} | {item[2]}")
        elif choice == "5":
            print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
            for n, ms1, ms2 in benchmark(SIZES):
                print(f"{n} | {ms1:.2f} | {ms2:.2f}")
        elif choice == "6":
            print("Đã đóng sổ lịch hẹn. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")


if __name__ == "__main__":
    main()
