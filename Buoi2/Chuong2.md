# Chương 2: Các kỹ thuật lập trình Python
 
**Học phần:** Thuật toán và ứng dụng · Mã học phần IT1.118.2 · 02 tín chỉ
**Đơn vị:** Bộ môn Khoa học máy tính, Khoa Công nghệ thông tin, Trường Đại học Giao thông Vận tải
 
## Mục tiêu
 
Nắm được 4 kỹ thuật lập trình Python thường dùng khi cài đặt thuật toán, biết chọn kỹ thuật phù hợp cho từng dạng bài toán và vận dụng qua các ví dụ kinh điển.
 
| Mục | Nội dung | Số tiết |
| --- | --- | --- |
| 2.1 | Kỹ thuật sinh (generator) | ~0.7 |
| 2.2 | Kỹ thuật đánh dấu (visited/flag) | ~0.7 |
| 2.3 | Kỹ thuật đếm (dùng dict) | ~0.8 |
| 2.4 | Kỹ thuật dùng thư viện itertools | ~0.8 |
 
## Mục lục
 
- [2.1 Kỹ thuật sinh (generator)](#21-kỹ-thuật-sinh-generator)
- [2.2 Kỹ thuật đánh dấu (visited/flag)](#22-kỹ-thuật-đánh-dấu-visitedflag)
- [2.3 Kỹ thuật đếm (dùng dict)](#23-kỹ-thuật-đếm-dùng-dict)
- [2.4 Kỹ thuật dùng thư viện itertools](#24-kỹ-thuật-dùng-thư-viện-itertools)
- [Thảo luận: chọn đúng kỹ thuật](#thảo-luận-chọn-đúng-kỹ-thuật)
- [Tổng kết](#tổng-kết)
 
---
 
## 2.1 Kỹ thuật sinh (generator)
 
Sinh dữ liệu "lười" (lazy): chỉ tạo giá trị khi cần đến.
 
### Generator là gì? `yield` khác `return` thế nào?
 
Generator là một hàm đặc biệt dùng từ khóa `yield` thay vì `return`. Mỗi lần gọi `next()`, hàm chạy tiếp tới `yield` kế tiếp rồi "tạm dừng", giữ nguyên trạng thái để lần sau chạy tiếp.
 
**Ưu điểm:** tiết kiệm bộ nhớ, không cần tạo toàn bộ danh sách kết quả cùng lúc. Rất hữu ích khi dữ liệu lớn hoặc vô hạn (dãy số, luồng dữ liệu).
 
**Hàm thường (`return`)**: tính hết rồi mới trả về toàn bộ danh sách.
 
```python
def binh_phuong(n):
    kq = []
    for i in range(n):
        kq.append(i*i)
    return kq
```
 
**Generator (`yield`)**: sinh từng giá trị, tới đâu tính tới đó.
 
```python
def binh_phuong_gen(n):
    for i in range(n):
        yield i*i
 
for x in binh_phuong_gen(5):
    print(x)
```
 
### Ví dụ 1: Dãy Fibonacci vô hạn
 
```python
def fibonacci_vo_han():
    a, b = 0, 1
    while True:            # khong co dieu kien dung!
        yield a
        a, b = b, a + b
 
gen = fibonacci_vo_han()
for _ in range(10):
    print(next(gen), end=" ")
# 0 1 1 2 3 5 8 13 21 34
```
 
> **Vì sao không dùng list?** Danh sách Fibonacci "vô hạn" không thể lưu hết trong bộ nhớ. Generator giải quyết gọn: chỉ lấy đúng số lượng cần bằng `next()` hoặc vòng `for` có giới hạn.
 
### Ví dụ 2: Sinh số nguyên tố kiểu "lười"
 
```python
def sinh_so_nguyen_to():
    n = 2
    da_tim = []                      # cac so nguyen to da sinh ra
    while True:
        if all(n % p != 0 for p in da_tim if p * p <= n):
            da_tim.append(n)
            yield n
        n += 1
 
gen = sinh_so_nguyen_to()
muoi_so_nt_dau = [next(gen) for _ in range(10)]
print(muoi_so_nt_dau)   # [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
```
 
### Ví dụ 3: Pipeline xử lý dữ liệu qua nhiều generator
 
```python
def sinh_so(n):
    for i in range(1, n + 1):
        yield i
 
def binh_phuong(nums):
    for x in nums:
        yield x * x
 
def loc_le(nums):
    for x in nums:
        if x % 2 != 0:
            yield x
 
# Ghep cac generator thanh 1 "day chuyen" xu ly:
ket_qua = loc_le(binh_phuong(sinh_so(10)))
print(list(ket_qua))   # [1, 9, 25, 49, 81]
```
 
### Thuật toán sinh cấu hình kế tiếp (mô hình cổ điển)
 
Theo "Giải thuật và lập trình" (Lê Minh Hoàng, ĐHSP Hà Nội) và giáo trình PTIT, **thuật toán sinh** là mô hình liệt kê mọi cấu hình tổ hợp (dãy nhị phân, hoán vị, tổ hợp...) theo thứ tự. Mỗi bước chỉ cần biết cấu hình hiện tại để tính ra đúng cấu hình kế tiếp.
 
> **Lưu ý:** generator/`yield` là cơ chế của Python để "sinh lười". Còn thuật toán sinh ở đây là một **giải thuật** cụ thể: cách tính cấu hình kế tiếp từ cấu hình hiện tại.
 
Mô hình chung:
 
```python
def Generation():
    khoi_tao_cau_hinh_dau_tien()
    while cau_hinh_chua_phai_cuoi_cung():
        dua_ra_cau_hinh_hien_tai()
        sinh_cau_hinh_ke_tiep()
```
 
### Ví dụ: Liệt kê dãy nhị phân theo thứ tự từ điển
 
```python
def day_nhi_phan_ke_tiep(x):
    """Cong them 1 (nhi phan, co nho) vao day bit x."""
    n = len(x)
    i = n - 1
    while i >= 0 and x[i] == 1:
        x[i] = 0
        i -= 1
    if i < 0:
        return None          # da la 11...1 -> het day
    x[i] = 1
    return x
 
x = [0, 0, 0]
while x is not None:
    print(x)
    x = day_nhi_phan_ke_tiep(x)
# [0,0,0] [0,0,1] [0,1,0] [0,1,1] [1,0,0] [1,0,1] [1,1,0] [1,1,1]
```
 
### Ví dụ: Sinh hoán vị kế tiếp theo thứ tự từ điển
 
```python
def hoan_vi_ke_tiep(a):
    n = len(a)
    i = n - 2
    while i >= 0 and a[i] >= a[i + 1]:      # tim i giam dan tu phai sang
        i -= 1
    if i < 0:
        return None                          # da la hoan vi cuoi cung
    j = n - 1
    while a[j] <= a[i]:
        j -= 1
    a[i], a[j] = a[j], a[i]                  # doi cho a[i], a[j]
    a[i+1:] = reversed(a[i+1:])               # dao nguoc phan duoi
    return a
 
a = [1, 2, 3]
while a is not None:
    print(a)
    a = hoan_vi_ke_tiep(a)
# [1,2,3] [1,3,2] [2,1,3] [2,3,1] [3,1,2] [3,2,1]
```
 
> **Liên hệ với itertools:** `itertools.permutations()` đã cài sẵn đúng thuật toán này. Hiểu nó giúp ta tự cài khi cần lọc cấu hình ngay trong lúc sinh.
 
---
 
## 2.2 Kỹ thuật đánh dấu (visited/flag)
 
Dùng mảng cờ để nhớ trạng thái "đã xử lý".
 
### Kỹ thuật đánh dấu là gì?
 
**Ý tưởng chung:** dùng một mảng hoặc tập hợp bool (`visited`, `used`, `mark`...) để ghi lại phần tử/ô nào "đã xử lý". Nhờ đó tránh lặp lại, tránh đếm trùng, hoặc loại bỏ dần các giá trị không hợp lệ.
 
**Ứng dụng phổ biến:**
- Sàng số nguyên tố.
- Tô màu, đếm vùng liên thông trên lưới.
- Sinh hoán vị (đánh dấu phần tử đã dùng).
- Duyệt đồ thị (sẽ học kỹ ở Chương 5).
 
### Ví dụ 1: Sàng Eratosthenes (đánh dấu hợp số)
 
```python
def sang_nguyen_to(n):
    danh_dau = [True] * (n + 1)     # True: coi la so nguyen to
    danh_dau[0] = danh_dau[1] = False
    p = 2
    while p * p <= n:
        if danh_dau[p]:
            for boi in range(p * p, n + 1, p):
                danh_dau[boi] = False   # danh dau boi cua p la hop so
        p += 1
    return [i for i in range(n + 1) if danh_dau[i]]
 
print(sang_nguyen_to(30))
# [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
```
 
### Ví dụ 2: Đếm số vùng liên thông (đảo) trên lưới
 
```python
def dem_so_dao(luoi):
    n, m = len(luoi), len(luoi[0])
    da_tham = [[False]*m for _ in range(n)]
    def danh_dau(r, c):                       # loang tu (r,c)
        if r<0 or r>=n or c<0 or c>=m or da_tham[r][c] or luoi[r][c]==0:
            return
        da_tham[r][c] = True
        for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:
            danh_dau(r+dr, c+dc)
    so_dao = 0
    for i in range(n):
        for j in range(m):
            if luoi[i][j]==1 and not da_tham[i][j]:
                danh_dau(i, j); so_dao += 1
    return so_dao
```
 
> **Đây chính là kỹ thuật loang (flood fill)**, sẽ được trình bày kỹ hơn dưới dạng BFS/DFS ở Chương 5 (Đồ thị nâng cao). Ở đây chỉ tập trung vào vai trò của mảng đánh dấu.
 
---
 
## 2.3 Kỹ thuật đếm (dùng dict)
 
Đếm tần suất bằng `dict`/`Counter` là nền tảng của rất nhiều bài toán.
 
### Đếm tần suất với `dict` và `Counter`
 
```python
# Cach 1: dict thuan voi get()
def dem_tan_suat(a):
    dem = {}
    for x in a:
        dem[x] = dem.get(x, 0) + 1
    return dem
 
# Cach 2: dung collections.Counter (gon hon)
from collections import Counter
dem = Counter([1, 1, 2, 3, 3, 3])
print(dem)                # Counter({3: 3, 1: 2, 2: 1})
print(dem.most_common(2)) # [(3, 3), (1, 2)]
```
 
### Ví dụ 1: Kiểm tra hai chuỗi có là Anagram
 
```python
from collections import Counter
 
def la_anagram(s, t):
    """VD: 'listen' va 'silent' la anagram cua nhau"""
    return Counter(s) == Counter(t)
 
print(la_anagram("listen", "silent"))   # True
print(la_anagram("apple", "papel"))     # True
print(la_anagram("abc", "abd"))         # False
```
 
> **Vì sao dùng `Counter` thay vì `sort()`?** So sánh 2 chuỗi bằng `sort()` mất O(n log n), còn dùng `Counter` (dict đếm tần suất) chỉ mất O(n), nhanh hơn khi chuỗi dài.
 
### Ví dụ 2: Gom nhóm các từ Anagram (Group Anagrams)
 
```python
def gom_nhom_anagram(ds_tu):
    nhom = {}
    for tu in ds_tu:
        khoa = "".join(sorted(tu))     # chuan hoa: sap xep chu cai
        nhom.setdefault(khoa, []).append(tu)
    return list(nhom.values())
 
tu = ["eat", "tea", "tan", "ate", "nat", "bat"]
print(gom_nhom_anagram(tu))
# [['eat','tea','ate'], ['tan','nat'], ['bat']]
```
 
### Ví dụ 3: Phần tử đa số và Hai số có tổng K
 
```python
# Phan tu da so: xuat hien > n/2 lan trong mang
from collections import Counter
def phan_tu_da_so(a):
    dem = Counter(a)
    for x, sl in dem.items():
        if sl > len(a) // 2:
            return x
 
# Hai so co tong bang K (Two Sum) - dung dict "bu tru"
def hai_so_tong_k(a, k):
    da_thay = {}                       # gia tri -> chi so
    for i, x in enumerate(a):
        if k - x in da_thay:
            return (da_thay[k - x], i)
        da_thay[x] = i
    return None
```
 
---
 
## 2.4 Kỹ thuật dùng thư viện itertools
 
Các hàm chính: `permutations`, `combinations`, `product`, `groupby`, `accumulate`.
 
### Giới thiệu module itertools
 
`itertools` là thư viện chuẩn của Python cung cấp các hàm sinh tổ hợp, hoán vị, tích Descartes hiệu quả, thay thế cho việc tự viết đệ quy sinh tổ hợp.
 
**Vì sao nên dùng:** được cài sẵn, tối ưu, trả về generator (lazy) nên tiết kiệm bộ nhớ ngay cả khi số tổ hợp rất lớn.
 
| Hàm | Ý nghĩa |
| --- | --- |
| `permutations(a, r)` | Mọi hoán vị có thứ tự, độ dài r (mặc định r = len(a)) |
| `combinations(a, r)` | Mọi tổ hợp không thứ tự, độ dài r, không lặp phần tử |
| `product(a, b, ...)` | Tích Descartes: mọi cách chọn 1 phần tử từ mỗi tập |
| `groupby(a, key)` | Gom nhóm các phần tử liên tiếp có cùng khóa `key` |
| `accumulate(a)` | Mảng cộng dồn (tổng tiền tố), tương đương `partial_sum` trong C++ |
 
### Ví dụ 1: `permutations` (sinh hoán vị)
 
```python
from itertools import permutations
 
# Bai toan: xep 3 ban An, Binh, Chi vao 3 ghe lien tiep
for cach_xep in permutations(["An", "Binh", "Chi"]):
    print(cach_xep)
# ('An','Binh','Chi')  ('An','Chi','Binh')
# ('Binh','An','Chi')  ('Binh','Chi','An')
# ('Chi','An','Binh')  ('Chi','Binh','An')
 
# Sinh moi so co 3 chu so khac nhau tu {1,2,3,4}
so = ["".join(map(str, p)) for p in permutations("1234", 3)]
print(len(so), so[:5])   # 24 ['123','124','132','142','143']
```
 
### Ví dụ 2: `combinations` (chọn tổ hợp)
 
```python
from itertools import combinations
 
# Bai toan: chon 2 trong 4 ban de lap doi truc nhat
ban = ["An", "Binh", "Chi", "Dung"]
for doi in combinations(ban, 2):
    print(doi)
# ('An','Binh') ('An','Chi') ('An','Dung')
# ('Binh','Chi') ('Binh','Dung') ('Chi','Dung')  -> 6 cach
 
# Kiem tra moi cap so trong mang co tong bang K khong
a = [2, 7, 11, 15]
cap_hop_le = [(x, y) for x, y in combinations(a, 2) if x + y == 9]
print(cap_hop_le)    # [(2, 7)]
```
 
### Ví dụ 3: `product` và `groupby`
 
```python
from itertools import product, groupby
 
# product: sinh moi ma PIN 2 chu so tu {0,1} (tich Descartes)
for pin in product("01", repeat=4):
    print("".join(pin), end=" ")
# 0000 0001 0010 0011 ... 1111   (16 ma)
 
# groupby: gom nhom diem thi da sap xep theo xep loai
diem = [("An",9),("Binh",9),("Chi",7),("Dung",7),("Em",5)]
diem.sort(key=lambda x: x[1], reverse=True)
for diem_so, nhom in groupby(diem, key=lambda x: x[1]):
    print(diem_so, "->", [ten for ten, _ in nhom])
```
 
> **Lưu ý với `groupby`:** chỉ gom đúng các phần tử **liên tiếp** có cùng khóa, vì vậy luôn phải `sort()` theo đúng khóa đó trước khi gọi `groupby`.
 
### Ví dụ 4: `accumulate` (mảng cộng dồn, tổng tiền tố)
 
Mảng cộng dồn ("tổng cuốn chiếu", prefix sum) là kỹ thuật kinh điển trong "Giải thuật và lập trình" (Lê Minh Hoàng): tính trước tổng dồn để trả lời tức thời O(1) mọi truy vấn tổng đoạn con, thay vì duyệt lại O(n) mỗi lần.
 
```python
from itertools import accumulate
 
a = [3, 7, -6, 5, 9, 11, 3, 21]
tong_don = [0] + list(accumulate(a))   # them 0 o dau cho de tinh doan
 
def tong_doan(l, r):        # tong a[l..r], 0-based, r bao gom
    return tong_don[r + 1] - tong_don[l]
 
print(tong_doan(2, 5))      # -6 + 5 + 9 + 11 = 19
```
 
> `accumulate()` chính là `partial_sum()` của C++ STL. Tiền xử lý O(n) một lần, mỗi truy vấn tổng đoạn sau đó chỉ O(1). Kỹ thuật này rất phổ biến trong các đề thi học sinh giỏi và lập trình thi đấu.
 
### Ví dụ 5: Mảng hiệu (cập nhật đoạn nhanh)
 
Mảng hiệu (difference array) là kỹ thuật "ngược" của mảng cộng dồn. Thay vì sửa từng phần tử trong đoạn `[l, r]` (tốn O(n) mỗi lần), ta chỉ sửa 2 đầu mút trong O(1), rồi `accumulate()` một lần cuối để khôi phục mảng gốc.
 
```python
from itertools import accumulate
 
def cong_doan(hieu, l, r, v):     # cong them v vao a[l..r]
    hieu[l] += v
    if r + 1 < len(hieu):
        hieu[r + 1] -= v
 
n = 8
hieu = [0] * (n + 1)
cong_doan(hieu, 1, 3, 5)          # cong 5 vao cac phan tu tu 1..3
cong_doan(hieu, 2, 5, -2)         # cong -2 vao cac phan tu tu 2..5
 
a = list(accumulate(hieu))[:n]    # khoi phuc mang goc bang cong don
print(a)                          # [0, 5, 3, 3, -2, -2, 0, 0]
```
 
---
 
## Thảo luận: chọn đúng kỹ thuật
 
**Bài toán:** Tìm tất cả các cách chia 6 sinh viên thành 2 nhóm 3 người để làm 2 đề tài khác nhau, sao cho không có hai sinh viên nào từng ở cùng nhóm với nhau ở kỳ trước.
 
Bài này nên phối hợp 3 trong 4 kỹ thuật đã học:
 
| Kỹ thuật | Vai trò trong bài toán trên |
| --- | --- |
| `itertools.combinations` | Sinh mọi cách chọn 3/6 người cho nhóm 1 (nhóm 2 là phần còn lại) |
| Kỹ thuật đánh dấu | Đánh dấu cặp "đã từng cùng nhóm" để loại các cách chia vi phạm |
| Kỹ thuật đếm | Đếm số cách chia hợp lệ tìm được |
 
---
 
## Tổng kết
 
- **Kỹ thuật sinh:** generator/`yield` (sinh lười) và thuật toán sinh cấu hình kế tiếp (Lê Minh Hoàng, PTIT), nền tảng của `itertools.permutations`.
- **Kỹ thuật đánh dấu (visited/flag):** ghi nhớ trạng thái đã xử lý, nền tảng của sàng số nguyên tố và loang vùng liên thông.
- **Kỹ thuật đếm (dict/Counter):** đếm tần suất O(n), giải quyết gọn anagram, phần tử đa số, tổng cặp số.
- **Thư viện itertools:** `permutations`, `combinations`, `product`, `groupby` và `accumulate` (mảng cộng dồn/tổng tiền tố), cùng kỹ thuật mảng hiệu đi kèm.
 
**Chương tiếp theo:** Chương 3 — Các cấu trúc dữ liệu Python: hàng đợi, ngăn xếp, hàng đợi hai đầu (`deque`), hàng đợi ưu tiên, `Counter`/`defaultdict` nâng cao và tìm kiếm nhị phân với module `bisect`.