# Phân tích và thiết kế: khung giờ cao điểm

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `parse_hour(text)` | str | int (0 đến 23) | thừa dấu cách vẫn lấy giờ, sai định dạng trả None |
| `count_by_hour(times)` | list các chuỗi | (list 24 số nguyên, số dòng lỗi) | bỏ qua dòng lỗi và tăng invalid, list rỗng trả ([0]*24, 0) |
| `peak_hour_message(times)` | list các chuỗi | str báo giờ cao điểm | bằng nhau chọn giờ nhỏ hơn, giờ < 10 thêm số 0, không có đơn hợp lệ báo chưa có đơn |

## 2. Vì sao 24 ô đếm là đủ; các ô khác 0 sau kịch bản chạy thử

Một ngày chỉ có 24 giờ từ 0 đến 23, chỉ cần đếm số đơn rơi vào từng giờ là tìm được giờ nhiều nhất, không cần lưu lại từng đơn.

| Giờ | Số đơn |
|---|---|
| 9 | 1 |
| 13 | 2 |
| 20 | 3 |
| 21 | 2 |

## 3. Các bước kiểm tra trong parse_hour

1. Dùng strip() xóa dấu cách hai đầu
2. Kiểm tra độ dài bằng 5 và vị trí giữa (s[2]) là dấu ":"
3. Kiểm tra các ký tự giờ và phút đều nằm từ "0" đến "9"
4. Đổi ra int, kiểm tra 0 <= giờ <= 23 và 0 <= phút <= 59

Kiểm tra độ dài và dấu ":" trước để không gọi int() vào chuỗi rỗng, thiếu số ("9:05") hoặc dính chữ ("ab:cd") làm báo lỗi.

## 4. Mã giả của peak_hour_message

```
counts, err = count_by_hour(times)
gio_max = -1, sl_max = 0
for h từ 0 đến 23:
    if counts[h] > sl_max:
        sl_max = counts[h]
        gio_max = h
if sl_max == 0 thì trả câu báo chưa có đơn hợp lệ
nếu gio_max < 10 thì ghép thêm "0" ở đầu
trả chuỗi thông báo giờ cao điểm
```

Duyệt h từ 0 đến 23 và chỉ đổi khi counts[h] > sl_max nên nếu bằng nhau vẫn giữ giờ nhỏ hơn.

## 5. Độ phức tạp

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| `parse_hour` | O(1) | O(1) |
| `count_by_hour` | O(n) | O(1) |
| `peak_hour_message` | O(n) | O(1) |

So với cách lưu tất cả các giờ rồi sắp xếp: lưu rồi sắp xếp tốn O(n log n) thời gian và O(n) bộ nhớ, còn 24 ô đếm chỉ mất O(n) thời gian và O(1) bộ nhớ.

## 6. Thêm khung giờ vắng nhất

Trong vòng lặp 24 giờ tìm thêm giờ có counts[h] nhỏ nhất nhưng lớn hơn 0. Độ phức tạp vẫn giữ nguyên O(n) thời gian, O(1) bộ nhớ.
