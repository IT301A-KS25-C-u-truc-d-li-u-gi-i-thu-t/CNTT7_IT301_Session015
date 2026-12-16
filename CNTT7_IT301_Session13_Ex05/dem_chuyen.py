def normalize(code):
    """Có sẵn. Mã tài xế chuẩn: bỏ khoảng trắng hai đầu, chữ in hoa."""
    return code.strip().upper()


def count_trips(log):
    counts = {}
    for code in log:
        code = normalize(code)
        counts[code] = counts.get(code, 0) + 1
    return counts


def drivers_reaching(counts, target):
    return [code for code in counts if counts[code] >= target]


if __name__ == '__main__':
    log = ["TX1001", "TX1002", "tx1001 ", "TX1003", "TX1001", " TX1002", "TX1004", "TX1001"]
    counts = count_trips(log)
    print("Số chuyến:", counts)
    print("Đạt thưởng (từ 2 chuyến):", drivers_reaching(counts, 2))
    big_log = ["TX%05d" % (i % 40000) for i in range(200000)]
    big = count_trips(big_log)
    print("Nhật ký lớn:", len(big_log), "dòng,", len(big), "tài xế, TX00007 chạy", big["TX00007"], "chuyến")
