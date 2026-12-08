from gia_co_phieu import make_prices, money, add_price, recent_average, best_trade, benchmark

SIZES = (50000, 100000, 200000)


def show_menu():
    print()
    print("===== SSI IBOARD - THEO DÕI GIÁ FPT =====")
    print("1. Thêm giá phiên mới")
    print("2. Xem k phiên gần nhất")
    print("3. Thời điểm mua bán tốt nhất trong quá khứ")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def show_recent(prices):
    try:
        count = int(input("Số phiên: "))
    except ValueError:
        raise ValueError("Số phiên phải là số nguyên dương") from None
    recent, average = recent_average(prices, count)
    if not recent:
        print("Chưa có giá phiên nào.")
        return
    print(", ".join(money(price) for price in recent))
    print(f"Trung bình {len(recent)} phiên: {money(average)}")


def show_trade(prices):
    trade = best_trade(prices)
    if trade is None:
        print("Không có cách mua bán nào có lãi.")
        return
    buy_session, sell_session, profit = trade
    print(f"Mua phiên {buy_session}, bán phiên {sell_session}: lãi {money(profit)} mỗi cổ phiếu.")


def show_benchmark():
    print("n | best_trade (ms) | getsizeof list giá (byte)")
    previous_ms = None
    for size, elapsed_ms, size_bytes in benchmark(SIZES):
        elapsed_text = f"{elapsed_ms:.2f}"
        if previous_ms is not None:
            elapsed_text += f" (x{elapsed_ms / previous_ms:.1f})"
        print(f"{size} | {elapsed_text} | {size_bytes}")
        previous_ms = elapsed_ms


def main():
    prices = make_prices()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
            if choice == "1":
                session = add_price(prices, input("Giá đóng cửa (đồng): "))
                print(f"Đã thêm phiên {session}.")
            elif choice == "2":
                show_recent(prices)
            elif choice == "3":
                show_trade(prices)
            elif choice == "4":
                show_benchmark()
            elif choice == "5":
                print("Lưu ý: số liệu chỉ để học, không phải khuyến nghị đầu tư. Tạm biệt!")
                return
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            print(f"Lỗi: {error}")
        except EOFError:
            return


if __name__ == "__main__":
    main()
