# Chương 1: Tổng quan về Python (IT1.118.2)

Tài liệu tóm tắt kiến thức cốt lõi của **Chương 1: Tổng quan về Python** thuộc học phần *Thuật toán và Ứng dụng* (Bộ môn Khoa học máy tính - Trường Đại học Giao thông Vận tải).

---

## 🎯 Mục tiêu chương học
* Nắm vững cú pháp cơ bản của Python: nhập/xuất dữ liệu, các kiểu dữ liệu chuẩn, toán tử và ép kiểu.
* Thao tác thành thạo với danh sách (`list`), kỹ thuật cắt lát (`slicing`), `list comprehension` và ma trận 2 chiều.
* Sử dụng thành thạo các cấu trúc điều khiển (`if/elif/else`, `for`, `while`, `break`, `continue`).
* Hiểu cách tổ chức hàm (`def`), tham số mặc định, `*args`/`**kwargs`, phạm vi biến (`local`/`global`) và đệ quy.
* Biết cách định nghĩa lớp (`class`), đối tượng, kế thừa cơ bản, `collections.namedtuple` và hàm ẩn danh `lambda` để phục vụ cài đặt thuật toán.

---

## 📚 Nội dung chi tiết

### 1.1. Python và Nhập xuất dữ liệu
* **Đặc điểm**: Ngôn ngữ thông dịch, gán kiểu tự động (*dynamic typing*), không cần dấu chấm phẩy `;` cuối dòng, sử dụng thụt lề (*indentation* - thường là 4 dấu cách) để phân chia khối lệnh.
* **Xuất dữ liệu (`print`)**:
  ```python
  a, b = 5, 10
  print(f"Tổng của {a} và {b} là: {a + b}")  # Sử dụng f-string
  ```
* **Nhập dữ liệu (`input`)**: Hàm `input()` luôn trả về kiểu chuỗi (`str`), cần ép kiểu khi xử lý số.
  ```python
  n = int(input())                          # Nhập 1 số nguyên
  a, b = map(int, input().split())          # Nhập nhiều số nguyên trên 1 dòng
  arr = list(map(int, input().split()))     # Nhập một mảng số nguyên
  ```
* **Các kiểu dữ liệu & Toán tử cần lưu ý**:
  * Kiểu cơ bản: `int` (số nguyên không giới hạn độ lớn), `float`, `str`, `bool`, `list`, `tuple` (bất biến), `dict` (ánh xạ `key: value`), `set` (tập hợp không trùng lặp).
  * Toán tử chia: `/` (chia thực, VD: `7 / 2 = 3.5`), `//` (chia lấy phần nguyên, VD: `7 // 2 = 3`), `%` (chia lấy dư), `**` (lũy thừa).

---

### 1.2. Danh sách (`list`) & Ma trận 2 chiều
* **Truy cập & Cắt lát (`Slicing`)**:
  ```python
  a = [10, 20, 30, 40, 50]
  print(a[0], a[-1])     # 10 50 (chỉ số âm đếm từ cuối lên)
  print(a[1:4])          # [20, 30, 40] (lấy từ index 1 đến 3)
  print(a[::-1])         # [50, 40, 30, 20, 10] (đảo ngược danh sách)
  ```
* **Các phương thức phổ biến**: `append(x)`, `insert(i, x)`, `remove(x)`, `pop(i)`, `sort(reverse=...)`, `reverse()`, `index(x)`, `count(x)`.
* **List Comprehension** (tạo danh sách ngắn gọn):
  ```python
  squares = [x * x for x in range(1, 6)]            # [1, 4, 9, 16, 25]
  evens = [x for x in range(10) if x % 2 == 0]      # [0, 2, 4, 6, 8]
  ```
* **⚠️ Lỗi kinh điển khi tạo ma trận 2 chiều**:
  * **SAI**: `mt = [[0] * m] * n` (Tất cả các hàng cùng trỏ vào 1 vùng nhớ; sửa 1 ô sẽ làm thay đổi cả cột).
  * **ĐÚNG**: `mt = [[0] * m for _ in range(n)]` (Tạo $n$ danh sách con độc lập).

---

### 1.3. Các lệnh điều khiển
* **Rẽ nhánh**: `if <điều_kiện>: ... elif <điều_kiện>: ... else: ...` kết hợp toán tử logic `and`, `or`, `not`.
* **Vòng lặp**:
  * `for i in range(start, stop, step):` (duyệt từ `start` đến `stop - 1`).
  * `for i, val in enumerate(arr):` (duyệt đồng thời cả chỉ số và giá trị).
  * `while <điều_kiện>:` kèm `break` (thoát vòng lặp ngay) và `continue` (bỏ qua lượt hiện tại).

---

### 1.4. Hàm (`function`) và Đệ quy
* **Cú pháp & Tham số linh hoạt**:
  ```python
  def min_max(arr):
      return min(arr), max(arr)   # Trả về nhiều giá trị dưới dạng tuple

  def tong(*args):                # Nhận số lượng tham số vị trí bất kỳ
      return sum(args)
  ```
* **Phạm vi biến**: Biến khai báo trong hàm là biến cục bộ (`local`). Muốn thay đổi giá trị biến toàn cục bên trong hàm, phải khai báo từ khóa `global <tên_biến>`.
* **Đệ quy (`Recursion`)**: Luôn phải xác định rõ **điều kiện dừng (*base case*)** và bước gọi lại chính nó. *(Lưu ý: Python mặc định giới hạn độ sâu đệ quy khoảng `1000` lần)*.

---

### 1.5. Lớp và Đối tượng (`class`)
Dùng để đóng gói các cấu trúc dữ liệu (như `Stack`, `Queue`, `Node` cây/đồ thị):
```python
class SinhVien:
    def __init__(self, ten, diem):   # Hàm khởi tạo
        self.ten = ten               # self đại diện cho chính đối tượng hiện tại
        self.diem = diem

    def hien_thi(self):
        print(f"{self.ten}: {self.diem}")
```

---

### 1.6. Cấu trúc gọn nhẹ `collections.namedtuple`
Tương đương với `struct` trong ngôn ngữ C, giúp truy cập trường dữ liệu bằng tên rõ ràng nhưng có tính chất **bất biến (*immutable*)**:
```python
from collections import namedtuple

Diem = namedtuple("Diem", ["x", "y"])
p = Diem(3, 4)
print(p.x, p.y)   # 3 4
```

---

### 1.7. Hàm ẩn danh `lambda`
Hàm viết gọn trên 1 dòng (`lambda tham_so: bieu_thuc`), thường dùng làm tiêu chí sắp xếp (`key`) hoặc kết hợp với `map()`, `filter()`:
```python
ds = [("An", 8.5), ("Binh", 9.0), ("Chi", 7.5)]
# Sắp xếp danh sách theo điểm giảm dần
ds.sort(key=lambda sv: sv[1], reverse=True)