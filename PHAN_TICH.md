# Phân tích và thiết kế: phân loại độ phức tạp từ số đo

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Báo lỗi / trả về trong các bẫy |
|---|---|---|---|
| `check_measurements` | Danh sách số đo measurements (list các bộ (n, số bước)) | Bản sao list đã xếp theo n tăng dần | Ít hơn 3 lần đo: ValueError("Cần ít nhất 3 lần đo."); bước <= 0: ValueError("Số bước phải lớn hơn 0."); n không tăng gấp đôi: ValueError("Các lần đo phải có n tăng gấp đôi."); list gốc giữ nguyên |
| `growth_ratios` | Danh sách số đo measurements (list các bộ (n, số bước)) | List tỉ lệ số bước lần sau / lần trước (làm tròn 2 chữ số) theo n tăng dần | Số đo không theo thứ tự vẫn tính đúng và không đổi list gốc; số đo lỗi sẽ ném ValueError từ check_measurements |
| `classify` | Danh sách số đo measurements (list các bộ (n, số bước)) | Chuỗi tên lớp độ phức tạp ("O(1)", "O(log n)", "O(n)", "O(n log n)", "O(n^2)", hoặc "Không xác định") | Có bước giảm (tỉ lệ < 1) hoặc tăng quá nhanh (r >= 5) trả về "Không xác định"; số đo lỗi ném ValueError |
| `report_line` | Tên báo cáo name (str) và measurements (list) | Chuỗi "<name>: <lớp> (tỉ lệ trung bình <r:.2f>)" | Nếu check_measurements báo ValueError thì bắt lỗi và trả về "<name>: số đo không hợp lệ - <thông báo lỗi>" |

## 2. Tỉ lệ của từng lớp khi n tăng gấp đôi; vì sao các ngưỡng tách được các lớp

| Lớp | Số bước n = 1.000 | n = 2.000 | Tỉ lệ |
|---|---|---|---|
| O(1) | 1 | 1 | 1.00 |
| O(log n) | 9 | 10 | 1.11 |
| O(n) | 1.000 | 2.000 | 2.00 |
| O(n log n) | 9.000 | 20.000 | 2.22 |
| O(n²) | 1.000.000 | 4.000.000 | 4.00 |

Vì sao các ngưỡng 1,5; 2,15; 3; 5 tách được các lớp:
O(1) luôn cùng số bước nên tách riêng ở dòng 1 (tỉ lệ 1,00).
O(log n) tăng rất chậm (khoảng 1,11) nên nằm gọn dưới ngưỡng 1,5.
O(n) tăng đúng 2,00, nằm giữa 1,5 và 2,15.
O(n log n) tăng khoảng 2,22 (hoặc ~2,18 với n lớn), vừa vượt qua 2,15 nhưng vẫn dưới 3.
O(n^2) tăng khoảng 4,00, nằm gọn trong khoảng từ 3 đến dưới 5. Còn từ 5 trở lên (như O(n^3) tăng 8 lần) hoặc < 1 (giảm dần) bị đẩy vào "Không xác định".

## 3. Vì sao check_measurements trả về bản sao
Vì nếu dùng measurements.sort() trực tiếp thì sẽ làm đảo lộn thứ tự list số đo mà người gọi truyền vào (vi phạm bẫy 4). Dùng sorted(...) tạo ra bản sao mới giúp dữ liệu gốc của các màn hình/hàm khác không bị thay đổi.

## 4. Độ phức tạp

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| check_measurements | O(m log m) | O(m) |
| growth_ratios | O(m log m) | O(m) |
| classify | O(m log m) | O(m) |
| report_line | O(m log m) | O(m) |

## Nghiên cứu mở rộng

timeit và time.perf_counter:
time.perf_counter() là đồng hồ đo thời gian chính xác cao cho một lần chạy, thường dùng khi muốn tự lấy hiệu t1 - t0. Còn module timeit được thiết kế riêng để đo benchmark các đoạn code nhỏ: nó tự tắt garbage collector lúc đo, chọn đồng hồ tốt nhất (trên Python hiện đại dùng perf_counter) và hỗ trợ chạy lặp nhiều lần bằng repeat().
Khi đo nên chạy lặp nhiều lần rồi lấy thời gian nhỏ nhất (min) vì máy tính luôn có các tiến trình nền chạy xen vào làm thời gian bị đội lên (nhiễu). Giá trị nhỏ nhất chính là lúc CPU chạy ít bị làm phiền nhất, phản ánh sát nhất tốc độ thật của hàm chứ không phải lấy trung bình.

| Hàm | n = 1.000 | 2.000 | 4.000 | 8.000 | classify |
|---|---|---|---|---|---|
| O(n) | 11.40 us | 25.10 us | 49.80 us | 96.50 us | O(n) |
| O(n²) | 5134.60 us | 24617.30 us | 103077.10 us | 422715.20 us | O(n^2) |

Phiên bản Python và máy đo: Python 3.15.2, máy Intel Core i7-12650H (đo trong nghien_cuu.py bằng timeit lặp 5 lần lấy min, đơn vị micro giây).

Vì sao phân loại bằng thời gian kém ổn định:
Không phải lúc nào đo bằng thời gian cũng phân loại đúng lớp (nhất là với n nhỏ như 1.000 hay khi máy đang bận). Thời gian thực tế bị ảnh hưởng bởi nhiều yếu tố ngoài thuật toán như chi phí gọi hàm, cấp phát bộ nhớ, bộ nhớ đệm CPU (cache), tiến trình nền của hệ điều hành hoặc Garbage Collector. Ví dụ ở lần đo O(n) trên, tỉ lệ từ 1.000 lên 2.000 là 2.20 (suýt chạm ngưỡng O(n log n)), hay đo 1 lần bằng perf_counter trên O(n^2) ra tỉ lệ 4.97 (suýt vượt 5.0 thành Không xác định). Ngược lại, đếm số bước là cố định trên cùng đầu vào nên phân loại chính xác tuyệt đối.

Nguồn đã đọc:
1. Tài liệu chính thức Python về timeit: https://docs.python.org/3/library/timeit.html
2. Tài liệu chính thức Python về time.perf_counter: https://docs.python.org/3/library/time.html#time.perf_counter
