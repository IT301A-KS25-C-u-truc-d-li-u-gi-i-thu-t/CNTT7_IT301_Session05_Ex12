"""Dọn danh sách đơn GrabFood của nhà hàng tại chỗ."""


def is_cancelled(status):
    """Có sẵn. True nếu trạng thái là đã hủy."""
    return status.strip().upper() == "CANCELLED"


def remove_cancelled(orders):
    n = len(orders)
    write = 0

    # Duyệt từng đơn, đưa đơn không bị hủy về đầu list
    for read in range(n):
        if not is_cancelled(orders[read][1]):
            orders[write] = orders[read]
            write += 1

    # Xóa phần thừa ở cuối list
    del orders[write:]

    return n - write


def keep_last(orders, k):
    n = len(orders)

    if k >= n:
        return 0

    if k <= 0:
        orders.clear()
        return n

    start = n - k

    # Dời k đơn cuối lên đầu list
    for i in range(k):
        orders[i] = orders[start + i]

    del orders[k:]

    return n - k


def cleanup_message(orders, k):
    cancelled = remove_cancelled(orders)
    old = keep_last(orders, k)

    return (
        f"Đã xóa {cancelled} đơn hủy, "
        f"bỏ {old} đơn cũ, còn {len(orders)} đơn."
    )


if __name__ == "__main__":
    orders = [
        ("GF1", "DONE"),
        ("GF2", "CANCELLED"),
        ("GF3", " cancelled "),
        ("GF4", "DONE"),
        ("GF5", "PENDING"),
        ("GF6", "Cancelled"),
        ("GF7", "DONE")
    ]

    same = orders

    print("Xóa đơn hủy:", remove_cancelled(orders), "|", orders)
    print("Giữ 3 đơn mới nhất:", keep_last(orders, 3), "|", orders)
    print("Vẫn là cùng một list:", same is orders)

    big = [
        (f"GF{k}", "CANCELLED" if k % 3 == 0 else "DONE")
        for k in range(200000)
    ]

    print(cleanup_message(big, 1000), "| đơn đầu:", big[0][0])