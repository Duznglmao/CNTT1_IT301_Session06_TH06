"""Chương trình menu dòng lệnh theo dõi giá cổ phiếu SSI. Chạy: python main.py"""
from gia_co_phieu import make_prices, money, add_price, recent_average, best_trade, benchmark

SIZES = (50000, 100000, 200000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== SSI IBOARD - THEO DÕI GIÁ FPT =====")
    print("1. Thêm giá phiên mới")
    print("2. Xem k phiên gần nhất")
    print("3. Thời điểm mua bán tốt nhất trong quá khứ")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    prices = make_prices()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ")
        match choice:
            case "1":
                try:
                    count = add_price(prices, input("Giá đóng cửa (đồng): "))
                    print(f"Đã thêm phiên {count}.")
                except ValueError as error:
                    print("Lỗi:", error)
            case "2":
                try:
                    k = int(input("Số phiên: "))
                    if k <= 0:
                        raise ValueError
                    recent, average = recent_average(prices, k)
                    print(", ".join(money(p) for p in recent))
                    print(f"Trung bình {len(recent)} phiên: {money(average)}")
                except ValueError:
                    print("Lỗi: Số phiên phải là số nguyên dương")
            case "3":
                deal = best_trade(prices)
                if deal is None:
                    print("Không có cách mua bán nào có lãi.")
                else:
                    buy, sell, profit = deal
                    print(f"Mua phiên {buy}, bán phiên {sell}: lãi {money(profit)} mỗi cổ phiếu.")
            case "4":
                print("n | best_trade (ms) | getsizeof list giá (byte)")
                previous = 0
                for n, ms, size in benchmark(SIZES):
                    ratio = f" (x{ms / previous:.1f})" if previous else ""
                    print(f"{n} | {ms:.2f}{ratio} | {size}")
                    previous = ms
            case "5":
                print("Lưu ý: số liệu chỉ để học, không phải khuyến nghị đầu tư. Tạm biệt!")
                return
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
