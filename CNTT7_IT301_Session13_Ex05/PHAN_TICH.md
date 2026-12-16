# PHÂN TÍCH – BÀI 05: ĐẾM CHUYẾN XE

## 1. Chạy tay mã cũ

| Dòng | Mã | counts sau khi xử lý |
|---|---|---|
| 1 | `'TX1001'` | `{'TX1001': 2}` |
| 2 | `'TX1002'` | `{'TX1001': 2, 'TX1002': 2}` |
| 3 | `'tx1001 '` | `{'TX1001': 2, 'TX1002': 2, 'tx1001 ': 2}` |
| 4 | `'TX1003'` | `{'TX1001': 2, 'TX1002': 2, 'tx1001 ': 2, 'TX1003': 2}` |
| 5 | `'TX1001'` | `{'TX1001': 3, 'TX1002': 2, 'tx1001 ': 2, 'TX1003': 2}` |
| 6 | `' TX1002'` | `{'TX1001': 3, 'TX1002': 2, 'tx1001 ': 2, 'TX1003': 2, ' TX1002': 2}` |
| 7 | `'TX1004'` | `{'TX1001': 3, 'TX1002': 2, 'tx1001 ': 2, 'TX1003': 2, ' TX1002': 2, 'TX1004': 2}` |
| 8 | `'TX1001'` | `{'TX1001': 4, 'TX1002': 2, 'tx1001 ': 2, 'TX1003': 2, ' TX1002': 2, 'TX1004': 2}` |

## 2. Lỗi đếm chuyến đầu

Dòng `counts[code] = counts.get(code, 1) + 1` lấy mặc định 1 khi chưa có khóa, rồi cộng 1 thành 2. Sửa mặc định thành 0 để chuyến đầu được tính là 1.

## 3. Độ phức tạp

`list(counts)` sao chép k khóa, tốn O(k) thời gian và bộ nhớ tạm; phép `in` trên list cũng tốn O(k) trong trường hợp xấu nhất. Với n dòng và tối đa k tài xế, tổng thời gian là O(nk), có thể là O(n²) khi k tăng theo n. Có thể dùng `if code in counts` để tra cứu O(1) trung bình. Tuy nhiên không cần if vì `counts[code] = counts.get(code, 0) + 1` xử lý cả hai trường hợp. Sau sửa, thời gian trung bình O(n) nếu độ dài mã được xem là cố định.

## 4. Đo hiệu năng thực tế

Dùng perf_counter, trung vị 3 lần chạy mỗi phiên bản, không tính thời gian tạo nhật ký; k = n/5. Đơn vị giây.

| n | k | Mã cũ | Mã sửa | Tăng mã cũ | Tăng mã sửa |
|---:|---:|---:|---:|---:|---:|
| 10000 | 2000 | 0.126275 | 0.001017 | — | — |
| 20000 | 4000 | 0.663958 | 0.002192 | 5.26 lần | 2.16 lần |
| 40000 | 8000 | 2.747983 | 0.004072 | 4.14 lần | 1.86 lần |

Khi n gấp đôi, mã cũ có xu hướng tăng khoảng 4 lần, mã mới khoảng 2 lần. Sai lệch thực tế phụ thuộc môi trường chạy. Nhật ký 200.000 dòng được đếm trong 0.027771 giây; đạt giới hạn 2 giây trên môi trường đo.

## 5. Chuẩn hóa

Phải gọi `normalize(code)` trước khi tra cứu hoặc cập nhật dict. Nếu chỉ chuẩn hóa khi in, các biến thể vẫn là khóa riêng, số chuyến bị chia nhỏ; nếu tạo dict mới bằng cách đổi khóa thì còn có thể ghi đè số chuyến.

## 6. Thứ tự khóa

Thứ tự sau sửa: TX1001, TX1002, TX1003, TX1004. Dict Python giữ thứ tự chèn khóa; cập nhật giá trị không đổi vị trí. `drivers_reaching` duyệt theo thứ tự đó nên không cần sắp xếp.

## 7. Năm bộ dữ liệu thử

| Nhật ký | Ngưỡng | counts mong đợi | Đạt thưởng |
|---|---:|---|---|
| `[]` | 2 | `{}` | `[]` |
| `['TX1']` | 1 | `{'TX1': 1}` | `['TX1']` |
| `['TX1', 'tx1 ', ' TX1']` | 2 | `{'TX1': 3}` | `['TX1']` |
| `['B', 'A', 'b', 'C', 'a']` | 2 | `{'B': 2, 'A': 2, 'C': 1}` | `['B', 'A']` |
| `['A', 'B']` | 2 | `{'A': 1, 'B': 1}` | `[]` |

## 8. Bộ nhớ

Dict kết quả chiếm O(k) bộ nhớ, ngoài dict chỉ cần O(1) biến phụ nếu độ dài mã cố định. Mã cũ cũng cần dict O(k) và thêm list khóa tạm O(k); mã mới loại bỏ list này. Bảng băm dùng bộ nhớ để tra cứu nhanh, giúp chốt sổ đúng hạn và đếm chính xác. Không cần tăng bậc bộ nhớ so với mã cũ.
