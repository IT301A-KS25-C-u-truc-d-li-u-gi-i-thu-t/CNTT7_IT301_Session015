class HashTable:
    """Bảng băm chuỗi móc nối, tự tăng gấp đôi số ô."""
    def __init__(self):
        self.buckets = [[] for _ in range(16)]
        self.size = 0

    def get(self, key):
        for k, value in self.buckets[hash(key) % len(self.buckets)]:
            if k == key:
                return value
        return None

    def put(self, key, value):
        bucket = self.buckets[hash(key) % len(self.buckets)]
        for i, (k, _) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return
        bucket.append((key, value))
        self.size += 1
        if self.size * 4 > len(self.buckets) * 3:
            old = self.buckets
            self.buckets = [[] for _ in range(len(old) * 2)]
            for chain in old:
                for k, v in chain:
                    self.buckets[hash(k) % len(self.buckets)].append((k, v))


def normalize(code):
    return code.strip().upper()


def is_valid_code(code):
    return len(code) in (6, 7) and code.startswith('TX') and code[2:].isascii() and code[2:].isdigit()


class DriverRegistry:
    def __init__(self):
        self.drivers = HashTable()
        self._available = 0

    def register(self, code, name):
        code = normalize(code)
        if not is_valid_code(code):
            return f'Mã không hợp lệ: {code}'
        if self.drivers.get(code) is not None:
            return f'Mã đã tồn tại: {code}'
        self.drivers.put(code, [name, 'Nghỉ'])
        return f'Đã đăng ký {code}: {name}'

    def set_status(self, code, status):
        if status not in ('Sẵn sàng', 'Đang chở khách', 'Nghỉ'):
            return f'Trạng thái không hợp lệ: {status}'
        code = normalize(code)
        driver = self.drivers.get(code)
        if driver is None:
            return f'Không có tài xế {code}'
        # Chỉ cập nhật bộ đếm khi trạng thái sẵn sàng thay đổi.
        self._available += int(status == 'Sẵn sàng') - int(driver[1] == 'Sẵn sàng')
        driver[1] = status
        return f'{code}: {status}'

    def lookup(self, code):
        code = normalize(code)
        driver = self.drivers.get(code)
        if driver is None:
            return f'Không có tài xế {code}'
        return f'{code} | {driver[0]} | {driver[1]}'

    def count_available(self):
        return self._available


if __name__ == '__main__':
    r = DriverRegistry()
    print(r.register('TX1001', 'Nguyễn Văn An'))
    print(r.register(' tx1002 ', 'Trần Thị Bình'))
    print(r.register('tx1001', 'Cường'))
    print(r.register('TX12a4', 'X'))
    for code, status in [('TX1001', 'Sẵn sàng'), ('TX1002', 'Sẵn sàng'), ('TX1002', 'Đang chở khách'), ('TX1001', 'Sẵn sàng'), ('TX9999', 'Nghỉ'), ('TX1001', 'Bay')]:
        print(r.set_status(code, status))
    print(r.lookup('TX1002'), '/', r.lookup('TX7777'))
    print('Đang sẵn sàng:', r.count_available())
