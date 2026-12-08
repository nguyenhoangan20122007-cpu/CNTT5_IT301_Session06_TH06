import sys
import timeit

SAMPLE = [97500, 98200, 96800, 95400, 99100, 101300, 100200, 102800, 101900, 103500]


def make_prices():
    return SAMPLE[:]


def make_big_prices(n):
    return [50000 + (k * 7919) % 30000 for k in range(n)]


def money(amount):
    return f"{amount:,}".replace(",", ".") + "đ"


def add_price(prices, text):
    try:
        price = int(text)
    except ValueError:
        raise ValueError("Giá phải là số nguyên từ 1.000 đến 10.000.000") from None
    if not 1000 <= price <= 10000000:
        raise ValueError("Giá phải là số nguyên từ 1.000 đến 10.000.000")
    prices.append(price)
    return len(prices)


def recent_average(prices, k):
    if k <= 0:
        raise ValueError("Số phiên phải là số nguyên dương")
    if not prices:
        return [], None
    recent = prices[-k:]
    return recent, sum(recent) // len(recent)


def best_trade(prices):
    if len(prices) < 2:
        return None
    lowest_price = prices[0]
    buy_session = 1
    best_profit = 0
    result = None

    for index in range(1, len(prices)):
        current_price = prices[index]
        profit = current_price - lowest_price
        if profit > best_profit:
            best_profit = profit
            result = (buy_session, index + 1, profit)
        if current_price < lowest_price:
            lowest_price = current_price
            buy_session = index + 1

    return result


def benchmark(sizes, number=5):
    rows = []
    for size in sizes:
        prices = make_big_prices(size)
        elapsed = timeit.timeit(lambda: best_trade(prices), number=number)
        rows.append((size, elapsed * 1000 / number, sys.getsizeof(prices)))
    return rows
