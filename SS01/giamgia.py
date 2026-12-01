


def _validate_percent(percent):
    """Kiểm tra phần trăm giảm giá hợp lệ (từ 1 đến 90)."""
    if percent < 1 or percent > 90:
        raise ValueError("Phần trăm giảm phải từ 1 đến 90.")


def discounted_price(price, percent):
    """Tính giá sau giảm, làm tròn xuống nghìn đồng và tối thiểu 1.000đ."""
    _validate_percent(percent)

    # Tính giá sau giảm bằng phép chia nguyên để lấy phần nguyên.
    new_price = price * (100 - percent) // 100

    # Làm tròn xuống bội số gần nhất của 1.000đ.
    new_price = new_price // 1000 * 1000

    # Giá sau giảm không được thấp hơn 1.000đ.
    if new_price < 1000:
        new_price = 1000

    return new_price


def apply_discount_in_place(prices, percent):
    """Cập nhật giá trực tiếp trong danh sách ban đầu, không tạo danh sách mới."""
    # Kiểm tra trước vòng lặp để danh sách không bị cập nhật dở dang.
    _validate_percent(percent)

    for i in range(len(prices)):
        prices[i] = discounted_price(prices[i], percent)
    # Không ghi return: Python tự động trả về None.


def discounted_copy(prices, percent):
    """Tạo và trả về danh sách giá mới; không thay đổi danh sách ban đầu."""
    _validate_percent(percent)

    result = []
    for price in prices:
        result.append(discounted_price(price, percent))

    return result


def total_after_discount(prices, percent):
    """Tính tổng giá sau giảm mà không thay đổi danh sách ban đầu."""
    _validate_percent(percent)

    total = 0
    for price in prices:
        total += discounted_price(price, percent)

    return total


if __name__ == "__main__":
    prices = [259000, 99000, 1490000, 1500]
    percent = 15

    print(
        f"Giá 259.000đ giảm {percent}%: "
        f"{discounted_price(259000, percent)}"
    )

    preview = discounted_copy(prices, percent)
    print(f"Xem trước: {preview} | giá gốc: {prices}")

    total = total_after_discount(prices, percent)
    print(f"Tổng nếu mua mỗi món một cái: {total}")

    result = apply_discount_in_place(prices, percent)
    print(f"Áp dụng tại chỗ trả về: {result}")
    print(f"Giá sau khi áp dụng: {prices}")

    empty_prices = []
    print(
        f"Gian hàng trống: {discounted_copy(empty_prices, percent)} "
        f"{total_after_discount(empty_prices, percent)}"
    )

    try:
        discounted_price(100000, 95)
    except ValueError as error:
        print(f"Giảm 95%: {error}")