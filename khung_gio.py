"""Tìm khung giờ cao điểm đặt hàng của gian hàng trên Shopee."""


def parse_hour(text):
    """Trả về giờ (số nguyên 0..23) của chuỗi thời điểm dạng "HH:MM", hoặc None nếu chuỗi không hợp lệ (xem đề, mục 2.1)."""
    s = text.strip()
    if len(s) != 5 or s[2] != ":":
        return None
    for c in s[0:2] + s[3:5]:
        if c < "0" or c > "9":
            return None
    h = int(s[0:2])
    m = int(s[3:5])
    if 0 <= h <= 23 and 0 <= m <= 59:
        return h
    return None


def count_by_hour(times):
    """Trả về (list 24 số đếm đơn theo giờ, số dòng không hợp lệ) (xem đề, mục 2.2)."""
    counts = [0] * 24  # cố định 24 ô nên bộ nhớ phụ O(1)
    err = 0
    for t in times:    # duyệt danh sách 1 lần nên thời gian O(n)
        h = parse_hour(t)
        if h is None:
            err += 1
        else:
            counts[h] += 1
    return counts, err


def peak_hour_message(times):
    """Trả về thông báo khung giờ cao điểm (xem đề, mục 2.3)."""
    counts, err = count_by_hour(times)
    gio_max = -1
    sl_max = 0
    for h in range(24):  # vòng lặp cố định 24 bước O(1), dùng > để giữ giờ sớm hơn
        if counts[h] > sl_max:
            sl_max = counts[h]
            gio_max = h
    if sl_max == 0:
        return f"Chưa có đơn hàng hợp lệ. Bỏ qua {err} dòng lỗi."
    if gio_max < 10:
        hh = "0" + str(gio_max)
    else:
        hh = str(gio_max)
    return f"Giờ cao điểm: {hh}:00 - {hh}:59 ({sl_max} đơn). Bỏ qua {err} dòng lỗi."


if __name__ == "__main__":
    times = ["20:15", " 09:05 ", "20:47", "13:30", "24:10", "21:02", "07:60", "20:59", "9:05", "13:01", "21:40"]
    print("parse_hour(\" 09:05 \"):", parse_hour(" 09:05 "), "| parse_hour(\"24:10\"):", parse_hour("24:10"))
    counts, invalid = count_by_hour(times)
    print("Số đơn lúc 20 giờ:", counts[20], "| số dòng lỗi:", invalid)
    print(peak_hour_message(times))
    print(peak_hour_message(["13:10", "08:00", "13:55", "08:30"]))
    print(peak_hour_message(["00:05", "23:59", "00:40"]))
    print(peak_hour_message(["25:00", "ab:cd"]))
    print(peak_hour_message([]))
