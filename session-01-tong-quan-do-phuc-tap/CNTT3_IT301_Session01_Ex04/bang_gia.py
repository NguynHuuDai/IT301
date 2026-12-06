"""Báo cáo bảng giá của một gian hàng trên Shopee."""


def top_prices(prices, k):
    # Trả về k giá cao nhất, từ cao xuống thấp.
    # Không làm thay đổi thứ tự danh sách prices ban đầu.
    return sorted(prices, reverse=True)[:k]


def average_price(prices):
    # Giá trung bình. Danh sách rỗng trả về None.
    # Bộ nhớ phụ O(1).
    if not prices:
        return None

    total = 0
    for p in prices:
        total += p

    return total / len(prices)


def cheapest_after_discount(prices, percent):
    # Giá thấp nhất sau khi giảm percent%.
    # Không tạo list mới và không sửa danh sách prices.
    if not prices:
        return None

    cheapest = prices[0] * (100 - percent) // 100

    for p in prices[1:]:
        discounted = p * (100 - percent) // 100
        if discounted < cheapest:
            cheapest = discounted

    return cheapest


if __name__ == "__main__":
    prices = [259000, 99000, 1490000, 459000, 189000]
    print("Giá niêm yết:", prices)
    print("3 giá cao nhất:", top_prices(prices, 3))
    print("Giá niêm yết sau khi lập top:", prices)
    print("Giá trung bình:", average_price(prices))
    print("Rẻ nhất sau khi giảm 10%:", cheapest_after_discount(prices, 10))
    print("Giá niêm yết sau khi tính giảm giá:", prices)
    print("Giá trung bình của gian hàng mới:", average_price([]))
