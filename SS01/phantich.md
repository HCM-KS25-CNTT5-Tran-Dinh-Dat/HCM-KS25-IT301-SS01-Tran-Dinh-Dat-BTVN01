# Phân tích bài tập giảm giá sản phẩm

## 1. Mục tiêu bài toán

Viết chương trình hỗ trợ một gian hàng Shopee tính giá sản phẩm sau khi giảm giá. Chương trình cần có bốn chức năng:

1. Tính giá sau giảm cho một sản phẩm.
2. Cập nhật giá ngay trong danh sách ban đầu.
3. Tạo một danh sách giá mới để xem trước, không làm thay đổi danh sách ban đầu.
4. Tính tổng tiền phải trả nếu mua mỗi sản phẩm một món, không làm thay đổi danh sách ban đầu.

## 2. Dữ liệu đầu vào

Danh sách giá mẫu:

```python
prices = [259000, 99000, 1490000, 1500]
```

Phần trăm giảm giá mẫu là `15` (tức giảm 15%). Phần trăm giảm hợp lệ phải nằm trong khoảng từ 1 đến 90.

## 3. Quy tắc tính giá

Thực hiện lần lượt các bước sau:

- Tính giá sau giảm theo phần trăm.
- Làm tròn **xuống** đến hàng nghìn đồng gần nhất.
- Nếu kết quả nhỏ hơn 1.000đ thì lấy giá cuối cùng là 1.000đ.

Công thức sử dụng phép toán số nguyên trong Python:

```python
new_price = price * (100 - percent) // 100
new_price = new_price // 1000 * 1000

if new_price < 1000:
    new_price = 1000
```

Ví dụ với sản phẩm giá `259000đ`, giảm `15%`:

```text
Giá sau giảm trước khi làm tròn = 259000 * 85 // 100 = 220150
Giá sau khi làm tròn xuống nghìn = 220000
```

Với sản phẩm giá `1500đ`, giảm `15%`, kết quả trước khi làm tròn là `1275đ`; làm tròn xuống nghìn được `1000đ`. Giá cuối cùng vẫn là `1000đ`.

## 4. Phân tích các hàm cần viết

### 4.1. `discounted_price(price, percent)`

**Nhiệm vụ:** Nhận giá một sản phẩm và phần trăm giảm, sau đó trả về giá mới.

**Các bước xử lý:**

1. Kiểm tra `percent` có nằm trong khoảng 1–90 hay không.
2. Nếu không hợp lệ, phát sinh lỗi `ValueError` với nội dung chính xác: `Phần trăm giảm phải từ 1 đến 90.`
3. Tính giá sau giảm bằng phép chia nguyên.
4. Làm tròn xuống bội số của 1.000.
5. Đảm bảo giá cuối cùng tối thiểu là 1.000đ.
6. Trả về giá mới; không cần tạo danh sách.

### 4.2. `apply_discount_in_place(prices, percent)`

**Nhiệm vụ:** Thay đổi giá trực tiếp trong danh sách `prices` ban đầu.

**Các bước xử lý:**

1. Kiểm tra phần trăm giảm trước khi bắt đầu cập nhật.
2. Duyệt các vị trí trong danh sách bằng `range(len(prices))`.
3. Tính giá mới và gán ngược lại vào đúng vị trí `prices[i]`.
4. Không tạo danh sách mới và không cần câu lệnh `return`, vì hàm phải trả về `None`.

Việc kiểm tra phần trăm trước vòng lặp giúp tránh trường hợp danh sách bị cập nhật một phần rồi mới phát hiện phần trăm không hợp lệ.

### 4.3. `discounted_copy(prices, percent)`

**Nhiệm vụ:** Tạo một danh sách mới chứa giá sau giảm, giữ nguyên danh sách gốc.

**Các bước xử lý:**

1. Kiểm tra phần trăm giảm.
2. Tạo danh sách rỗng `result`.
3. Duyệt từng giá trong `prices`.
4. Tính giá sau giảm và thêm vào `result` bằng `append()`.
5. Trả về `result`.

Sau khi gọi hàm, `prices` vẫn giữ nguyên; danh sách mới có cùng số lượng phần tử và cùng thứ tự sản phẩm.

### 4.4. `total_after_discount(prices, percent)`

**Nhiệm vụ:** Tính tổng giá sau giảm của tất cả sản phẩm, mỗi sản phẩm một món.

**Các bước xử lý:**

1. Kiểm tra phần trăm giảm.
2. Khởi tạo biến `total = 0`.
3. Duyệt từng giá trong danh sách.
4. Tính giá sau giảm rồi cộng trực tiếp vào `total`.
5. Trả về `total`.

Hàm chỉ cần một biến tổng, không cần tạo danh sách mới và không thay đổi `prices`.

## 5. Kết quả mong đợi với dữ liệu mẫu

Với danh sách `[259000, 99000, 1490000, 1500]` và mức giảm 15%:

| Giá ban đầu | Giá sau giảm |
|---:|---:|
| 259.000đ | 220.000đ |
| 99.000đ | 84.000đ |
| 1.490.000đ | 1.266.000đ |
| 1.500đ | 1.000đ |

Danh sách xem trước là:

```python
[220000, 84000, 1266000, 1000]
```

Tổng tiền nếu mua mỗi sản phẩm một món là:

```text
220000 + 84000 + 1266000 + 1000 = 1571000đ
```

Danh sách gốc không bị thay đổi khi gọi `discounted_copy()` hoặc `total_after_discount()`. Chỉ `apply_discount_in_place()` cập nhật danh sách gốc và hàm này trả về `None`.

## 6. Xử lý trường hợp đặc biệt

- **Danh sách rỗng:** Các hàm xử lý danh sách vẫn hoạt động. `discounted_copy([])` trả về `[]`, `total_after_discount([])` trả về `0`, còn `apply_discount_in_place([])` không thay đổi gì và trả về `None`.
- **Phần trăm không hợp lệ:** Nếu phần trăm nhỏ hơn 1 hoặc lớn hơn 90, các hàm phát sinh `ValueError` với thông báo đã quy định. Việc kiểm tra được thực hiện trước khi duyệt danh sách, kể cả khi danh sách rỗng.
- **Giá sau giảm thấp:** Nếu kết quả sau khi làm tròn thấp hơn 1.000đ, chương trình lấy mức giá tối thiểu là 1.000đ.

## 7. Phân tích độ phức tạp

Gọi `n` là số sản phẩm trong danh sách `prices`.

| Hàm | Độ phức tạp thời gian | Bộ nhớ phụ | Giải thích |
|---|---|---|---|
| `discounted_price()` | `O(1)` | `O(1)` | Chỉ thực hiện một số phép tính và phép so sánh cố định. |
| `apply_discount_in_place()` | `O(n)` | `O(1)` | Duyệt qua n phần tử và sửa trực tiếp từng phần tử; không tạo danh sách mới. |
| `discounted_copy()` | `O(n)` | `O(n)` | Duyệt n phần tử và tạo danh sách kết quả có tối đa n phần tử. |
| `total_after_discount()` | `O(n)` | `O(1)` | Duyệt n phần tử nhưng chỉ dùng thêm biến `total`. |

### So sánh bộ nhớ khi có 200.000 sản phẩm

- `apply_discount_in_place()`: dùng lại danh sách ban đầu và cập nhật từng phần tử, nên không cần thêm một danh sách có 200.000 phần tử.
- `discounted_copy()`: giữ nguyên danh sách ban đầu và tạo thêm danh sách kết quả gồm 200.000 phần tử. Vì vậy, bộ nhớ phụ tăng tuyến tính theo số sản phẩm, tức `O(n)`.
- `total_after_discount()`: không tạo danh sách kết quả; chỉ lưu tổng tiền trong một biến, nên bộ nhớ phụ là `O(1)`.

## 8. Kết luận

Bài tập yêu cầu phân biệt rõ ba cách xử lý danh sách: cập nhật trực tiếp danh sách gốc, tạo danh sách mới và chỉ tính một giá trị tổng. Cả ba cách đều cần duyệt qua danh sách nên có độ phức tạp thời gian `O(n)`, nhưng mức sử dụng bộ nhớ phụ khác nhau: `O(1)`, `O(n)` và `O(1)` tương ứng. Hàm tính giá cho một sản phẩm có độ phức tạp thời gian và bộ nhớ `O(1)`.