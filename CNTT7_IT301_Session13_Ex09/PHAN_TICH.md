# Bài 09 – Sổ tài xế Xanh SM

## 1. Input/Output

| Hàm | Đầu vào | Đầu ra và trường hợp biên |
|---|---|---|
| normalize | code: str | str viết hoa, bỏ khoảng trắng hai đầu; chuỗi rỗng vẫn rỗng |
| is_valid_code | code: str đã chuẩn hóa | bool; True nếu TX + 4 hoặc 5 chữ số ASCII, False nếu sai dạng |
| register | code, name: str | str: Đã đăng ký CODE: NAME; Mã không hợp lệ: CODE; Mã đã tồn tại: CODE. Tên cũ không đổi; trạng thái mới là Nghỉ |
| set_status | code, status: str | str: CODE: STATUS; Trạng thái không hợp lệ: STATUS (ưu tiên); Không có tài xế CODE. Lệnh lỗi không đổi bộ đếm |
| lookup | code: str | str: CODE \| NAME \| STATUS hoặc Không có tài xế CODE |
| count_available | không có | int, ban đầu 0; lặp trạng thái không tăng thêm |
| HashTable.get | key: str | giá trị lưu hoặc None nếu không có |
| HashTable.put | key: str, value: list | None; thêm hoặc cập nhật, tự mở rộng khi cần |

## 2. Thiết kế

Mỗi khóa là mã chuẩn hóa, giá trị là list [name, status]. List có thể sửa tại chỗ bằng driver[1] = status, không cần put lại. Bảng dùng các bucket chứa cặp khóa và giá trị; khi hệ số tải vượt 0,75 thì tăng gấp đôi và băm lại.

Ví dụ minh họa nếu hai mã va chạm (vị trí thực tế phụ thuộc hash):

```text
bucket[i] --> (TX1001, [Nguyễn Văn An, Nghỉ])
          --> (TX1002, [Trần Thị Bình, Nghỉ])
_available = 0
```

## 3. Chạy tay sáu lệnh

| Lệnh | TX1001 | TX1002 | Bộ đếm |
|---|---|---|---:|
| Ban đầu | Nghỉ | Nghỉ | 0 |
| TX1001: Sẵn sàng | Sẵn sàng | Nghỉ | 1 |
| TX1002: Sẵn sàng | Sẵn sàng | Sẵn sàng | 2 |
| TX1002: Đang chở khách | Sẵn sàng | Đang chở khách | 1 |
| TX1001: Sẵn sàng | Sẵn sàng | Đang chở khách | 1 |
| TX9999: Nghỉ (không tồn tại) | Sẵn sàng | Đang chở khách | 1 |
| TX1001: Bay (sai trạng thái) | Sẵn sàng | Đang chở khách | 1 |

## 4. Bộ đếm O(1)

Duyệt 100.000 tài xế trong mỗi lần gọi sẽ cần 100.000 × 100.000 = 10.000.000.000 phép so sánh trạng thái. Thay vào đó, lưu _available; cộng 1 khi chuyển vào Sẵn sàng, trừ 1 khi chuyển ra, giữ nguyên nếu không thay đổi tính sẵn sàng. Hàm đếm chỉ trả về biến này.

## 5. Kiểm tra trùng

Dùng HashTable.get(code) is not None, trung bình O(1) với mã có độ dài giới hạn và hệ số tải được kiểm soát. Chuẩn hóa trước để các mã tx1001, TX1001 và chuỗi có khoảng trắng cùng một khóa. Không ghi đè khi trùng.

## 6. Dữ liệu thử

Các kết quả thực tế dưới đây được xác nhận bằng sáu test đã chạy.

| Đầu vào | Mong đợi | Thực tế |
|---|---|---|
| Đăng ký TX1001, An; tra cứu | TX1001 \| An \| Nghỉ | Khớp |
| Đăng ký ` tx1002 `, Bình; tra Tx1002 | TX1002 \| Bình \| Nghỉ | Khớp |
| Đăng ký TX1001 rồi tx1001 | Mã đã tồn tại: TX1001 | Khớp |
| Mã rỗng, TX, TX123, TX123456, TX12a4, AB1234 | Mã không hợp lệ: + mã chuẩn | Khớp |
| Hai tài xế sẵn sàng, đặt lặp một người rồi chuyển người kia sang Đang chở khách | Bộ đếm 1 | Khớp |
| TX9999, Bay | Trạng thái không hợp lệ: Bay | Khớp |
| 100.000 tài xế, đổi trạng thái một nửa, đếm 100.000 lần | 50.000; tổng 5.000.000.000; dưới 3 giây | Khớp, test đạt |

Kết quả pytest: 6 passed in 0.77s (toàn bộ bộ test, không phải thời gian riêng của test lớn).

## 7. Độ phức tạp

Gọi n là số tài xế, L là độ dài mã nhập, M là độ dài tên hoặc thông báo. Giả sử phân bố băm tốt.

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| normalize | O(L) | O(L) chuỗi mới |
| is_valid_code | O(1) do kiểm tra độ dài trước | O(1) |
| HashTable.__init__ | O(1) | O(1) |
| HashTable.get | O(1) trung bình với khóa hợp lệ; O(n) xấu nhất | O(1) |
| HashTable.put | O(1) trung bình khấu hao; O(n) khi mở rộng hoặc va chạm cực đoan | O(1) thường, O(n) khi mở rộng |
| DriverRegistry.__init__ | O(1) | O(1) |
| register | O(L + M + 1) trung bình khấu hao; O(n + L + M) xấu nhất | O(L + M) thường; O(n + L + M) khi mở rộng |
| set_status | O(L + M + 1) trung bình; O(n + L + M) xấu nhất | O(L + M) |
| lookup | O(L + M + 1) trung bình; O(n + L + M) xấu nhất | O(L + M) |
| count_available | O(1) | O(1) |

Tổng bộ nhớ lưu trữ là O(n) nếu độ dài tên giới hạn; nếu không, cộng tổng độ dài tên. Bảng duy trì hệ số tải nên chuỗi va chạm trung bình ngắn. Mở rộng tốn O(n) nhưng xảy ra theo cấp số nhân. Bộ đếm chỉ cần một biến số nguyên, không cần duyệt bảng.

## Ghi chú

Không có tệp starter gốc trong dữ liệu được cung cấp và không tải được từ GitHub. HashTable và normalize được dựng lại theo đặc tả; cần đối chiếu với starter nếu yêu cầu giữ nguyên tuyệt đối các phần có sẵn.
