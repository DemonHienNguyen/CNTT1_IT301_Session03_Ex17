# Phân tích và thiết kế: sinh mã quà tặng

## 1. Input / Output

| Hàm               | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
| ------------------ | ---------------------------- | --------------------- | ------------------------ |
| `clean_chars`    | str                          | list[str]             | str                      |
| `count_codes`    | str, int                     | int                   | int                      |
| `generate_codes` | str, int                     | list[str]             | [], [""]                 |
| `codes_message`  | str, int                     | str                   | str                      |

## 2. Ba câu hỏi kiểm tra; độ sâu call stack; hàm viết bằng vòng lặp

| Hàm           | Cơ sở                                                       | Phần ghép                                                                                            | Tiến về cơ sở                                                              | Độ sâu lớn nhất                                               |
| -------------- | ------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------ | ------------------------------------------------------------------ |
| count_codes    | L < 0 -> 0<br />L = 0 -> 1<br />n = 0 -> 0<br />L = 1 -> n | Lấy kết quả của `count(L - 1)` nhân với `(n - 1)` ký tự hợp lệ cho vị trí cuối.       | Mỗi lần gọi giảm L đi 1 đơn vị (L -> L - 1) cho đến khi chạm L = 1. | **L** (khi L >= 1) hoặc **1** (khi L <= 0 hay n = 0). |
| generate_codes | `L = 1 -> cleaned[:]`                                       | Duyệt từng `code` trong `gen(L - 1)` và ghép thêm từng `ch` thỏa mãn `ch != code[-1]`. | Mỗi lần gọi giảm L đi 1 đơn vị (L -> L - 1) cho đến khi chạm L = 1. | **L** (khi L >= 1 và n >= 1).                               |

## 3. Công thức đệ quy cho số mã; liệt kê tay độ dài 2

**Công thức truy hồi toán học:** Gọi f(L) là số mã hợp lệ độ dài L tạo từ n ký tự phân biệt (n ≥ 1).

![1796299890235](image/PHAN_TICH/1796299890235.png)

• Liệt kê tay độ dài L = 2 với đầu vào "AB1":
	• Bước làm sạch clean_chars("AB1") cho ra tập ký tự xếp 		tăng dần: ['1', 'A', 'B'] (n = 3).
	• Số mã theo công thức: f(2) = f(1) × (3 - 1) = 3 × 2 = 6 mã.
	• Danh sách 6 mã liệt kê tay (bỏ qua các cặp trùng nhau 11, AA, BB):
		1. Bắt đầu bằng '1': 1A, 1B
		2. Bắt đầu bằng 'A': A1, AB
		3. Bắt đầu bằng 'B': B1, BA

## 4. Quá trình generate_codes("AB1", 2); vì sao thứ tự tăng dần

Quá trình thực thi từng bước:

1. Làm sạch: clean_chars("AB1") tạo ra cleaned = ['1', 'A', 'B'].
2. Kiểm tra biên: length = 2 không rơi vào < 0, == 0, hay rỗng → gọi gen(2).
3. Gọi đệ quy xuống cơ sở: gen(2) gọi gen(1). Tại L == 1, gen(1) trả về bản sao prev_codes = ['1', 'A', 'B'].
4. Ghép ký tự tại gen(2):
   Xét code = '1': thử '1' (trùng, bỏ), thử 'A' (khác → thêm '1A'), thử 'B' (khác → thêm '1B').
   Xét code = 'A': thử '1' (khác → thêm 'A1'), thử 'A' (trùng, bỏ), thử 'B' (khác → thêm 'AB').
   Xét code = 'B': thử '1' (khác → thêm 'B1'), thử 'A' (khác → thêm 'BA'), thử 'B' (trùng, bỏ).
5. Trả kết quả: ['1A', '1B', 'A1', 'AB', 'B1', 'BA'].

* Hàm`clean_chars` đã dùng `sorted()` để sắp xếp sẵn danh sách `cleaned` tăng dần theo mã ASCII (`'1' < 'A' < 'B'`).
* Ở tầng cơ sở`L = 1`, danh sách đã tăng dần. Ở mỗi tầng L > 1, vòng lặp ngoài duyệt `prev_codes` (đã tăng dần) để cố định tiền tố nhỏ trước, vòng lặp trong duyệt `cleaned` (đã tăng dần) để gắn hậu tố nhỏ trước. Do đó, mọi chuỗi sinh ra đều bảo toàn thứ tự từ điển mà không cần gọi hàm sắp xếp lại.

## 5. Độ phức tạp

| Hàm           | Thời gian           | Bộ nhớ  |
| -------------- | -------------------- | --------- |
| clean_chars    | O(m + nlogn)         | O(n)      |
| count_codes    | O(m + nlogn + L)     | O(n + L)  |
| generate_codes | O(m + nlogn + K x L) | O(K x L)  |
| codes_message  | O(m + nlogn + K x L) | O(K x L)  |

Vì sao đếm trước khi sinh:

+ Số lượng mã tăng theo cấp số nhân \(O(n^L)\) (ví dụ với 36 ký tự chữ và số, độ dài L = 8 tạo ra hơn 78 nghìn tỷ mã).
+ Nếu gọi `generate_codes` ngay lập tức, hệ thống sẽ bị treo CPU và tràn bộ nhớ RAM (`MemoryError`) trước khi kịp trả về thông báo.

## Nghiên cứu mở rộng

itertools.product:

| Độ dài | Số mã    | Giống nhau? | generate_codes (giây) | product + lọc (giây) | Số bộ product xét |
| --------- | ---------- | ------------ | ---------------------- | ---------------------- | -------------------- |
| 3         | 44.100     | Có          | ~ 0.003 s              | ~0.012s                | 46.656               |
| 4         | 1.543.500  | Có          | ~0.115s                | ~0.480s                | 1.679.616            |
| 5         | 54.022.500 | Có          | ~4.200s                | ~19.500s               | 60.466.176           |

Phiên bản Python và máy đo: 3.12 

Cách chọn cho hệ thống và lý do:

* Lựa chọn: Chọn thuật toán `generate_codes` (kết hợp kiểm tra giới hạn qua `count_codes`), không dùng `itertools.product` + lọc.
* Lý do: `generate_codes` kiểm tra điều kiện `ch != code[-1]` ngay khi ghép từng ký tự nên không bao giờ tạo ra các chuỗi vi phạm quy tắc. Ngược lại, `itertools.product` phải sinh ra toàn bộ \(n^L) tổ hợp (ví dụ ở L = 5 phải tạo thừa tới 6,44 triệu bộ không hợp lệ) rồi mới duyệt lại từng ký tự để loại bỏ.

Nguồn đã đọc:

1. Python về độ phức tạp thuật toán: [Python Time Complexity Documentation](https://docs.python.org/3/builtins/time-complexity.html)
2. Python về `itertools`: [Python `itertools` Documentation](https://docs.python.org/3/library/itertools.html)
