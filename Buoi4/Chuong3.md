# Chương 3: Các cấu trúc dữ liệu Python
 
**Học phần:** Thuật toán và ứng dụng · Mã học phần IT1.118.2 · 02 tín chỉ
**Đơn vị:** Bộ môn Khoa học máy tính, Khoa Công nghệ thông tin, Trường Đại học Giao thông Vận tải
 
## Mục tiêu
 
Nắm vững các cấu trúc dữ liệu lõi của Python (`deque`, list làm stack, `heapq`, `Counter`/`defaultdict`, `bisect`), biết chọn đúng cấu trúc cho từng dạng bài toán qua các ví dụ kinh điển.
 
| Mục | Nội dung | Số tiết |
| --- | --- | --- |
| 3.1 | Hàng đợi (queue) | ~0.5 |
| 3.2 | Ngăn xếp (stack) | ~0.5 |
| 3.3 | Hàng đợi hai đầu (deque) | ~0.5 |
| 3.4 | Hàng đợi ưu tiên (priority queue) | ~0.5 |
| 3.5 | Đếm và gom nhóm nâng cao: `Counter`, `defaultdict` | ~0.5 |
| 3.6 | Tìm kiếm nhị phân trên dãy có thứ tự: module `bisect` | ~0.5 |
| 3.7 | Cây phân đoạn (Segment Tree) và cây khoảng (Interval Tree) | - |
 
## Mục lục
 
- [3.1 Hàng đợi (queue)](#31-hàng-đợi-queue)
- [3.2 Ngăn xếp (stack)](#32-ngăn-xếp-stack)
- [3.3 Hàng đợi hai đầu (deque)](#33-hàng-đợi-hai-đầu-deque)
- [3.4 Hàng đợi ưu tiên (priority queue)](#34-hàng-đợi-ưu-tiên-priority-queue)
- [3.5 Counter và defaultdict](#35-counter-và-defaultdict)
- [3.6 Tìm kiếm nhị phân với bisect](#36-tìm-kiếm-nhị-phân-với-bisect)
- [3.7 Segment Tree và Interval Tree](#37-segment-tree-và-interval-tree)
- [Thảo luận](#thảo-luận-chọn-đúng-cấu-trúc-dữ-liệu)
- [Tổng kết](#tổng-kết)
 
---
 
## 3.1 Hàng đợi (queue)
 
Vào trước ra trước (FIFO), dùng `collections.deque`.
 
**FIFO (First In, First Out):** phần tử vào trước sẽ ra trước, giống xếp hàng mua vé.
 
**Vì sao dùng `deque`, không dùng list:** `list.pop(0)` tốn O(n) vì phải dịch chuyển toàn bộ phần tử còn lại, còn `deque.popleft()` chỉ tốn O(1).
 
```python
from collections import deque
 
hang_doi = deque()
hang_doi.append("Khach 1")
hang_doi.append("Khach 2")
hang_doi.append("Khach 3")
 
print(hang_doi.popleft())   # Khach 1 (vao truoc, ra truoc)
print(hang_doi)              # deque(['Khach 2', 'Khach 3'])
```
 
### Ví dụ: Trò chơi Truyền tin (Hot Potato / Josephus)
 
```python
from collections import deque
 
def hot_potato(danh_sach, buoc):
    hang_doi = deque(danh_sach)
    while len(hang_doi) > 1:
        hang_doi.rotate(-buoc)      # xoay vong 'buoc' nguoi
        hang_doi.popleft()          # nguoi o dau hang bi loai
    return hang_doi[0]
 
nguoi_choi = ["An", "Binh", "Chi", "Dung", "Em"]
print(hot_potato(nguoi_choi, 3))    # nguoi thang cuoc -> An
```
 
---
 
## 3.2 Ngăn xếp (stack)
 
Vào sau ra trước (LIFO), dùng `list`.
 
**LIFO (Last In, First Out):** phần tử vào sau sẽ ra trước, giống chồng đĩa chỉ lấy được đĩa trên cùng.
 
Python dùng list làm stack: `append()` và `pop()` thao tác ở cuối danh sách đều là O(1), không cần thư viện riêng.
 
```python
ngan_xep = []
ngan_xep.append(1)
ngan_xep.append(2)
ngan_xep.append(3)
 
print(ngan_xep.pop())   # 3 (vao sau, ra truoc)
print(ngan_xep)          # [1, 2]
```
 
### Ví dụ 1: Kiểm tra ngoặc hợp lệ (Valid Parentheses)
 
```python
def kiem_tra_ngoac_hop_le(s):
    ngan_xep = []
    doi = {')': '(', ']': '[', '}': '{'}
    for ch in s:
        if ch in "([{":
            ngan_xep.append(ch)
        elif ch in ")]}":
            if not ngan_xep or ngan_xep.pop() != doi[ch]:
                return False
    return not ngan_xep      # rong nghia la moi ngoac da khop het
 
print(kiem_tra_ngoac_hop_le("{[()]}"))   # True
print(kiem_tra_ngoac_hop_le("{[(])}"))   # False
```
 
### Ví dụ 2: Min Stack (lấy giá trị nhỏ nhất trong O(1))
 
```python
class MinStack:
    def __init__(self):
        self.stack = []
        self.min_stack = []      # dinh luon la gia tri nho nhat hien tai
 
    def push(self, x):
        self.stack.append(x)
        m = min(x, self.min_stack[-1]) if self.min_stack else x
        self.min_stack.append(m)
 
    def pop(self):
        self.stack.pop()
        self.min_stack.pop()
 
    def get_min(self):
        return self.min_stack[-1]    # O(1), khong can duyet lai
 
s = MinStack()
s.push(5); s.push(2); s.push(7)
print(s.get_min())   # 2
```
 
---
 
## 3.3 Hàng đợi hai đầu (deque)
 
Thao tác O(1) ở cả hai đầu, là nền tảng của deque "đơn điệu".
 
### Ví dụ 1: Giá trị lớn nhất trong cửa sổ trượt
 
```python
from collections import deque
 
def max_cua_so_truot(a, k):
    dq = deque()          # luu chi so, gia tri giam dan trai->phai
    ket_qua = []
    for i, x in enumerate(a):
        while dq and dq[0] <= i - k:
            dq.popleft()             # loai chi so da ra khoi cua so
        while dq and a[dq[-1]] < x:
            dq.pop()                 # loai cac gia tri nho hon x
        dq.append(i)
        if i >= k - 1:
            ket_qua.append(a[dq[0]])
    return ket_qua
 
print(max_cua_so_truot([1,3,-1,-3,5,3,6,7], 3))
# [3, 3, 5, 5, 6, 7]
```
 
### Ví dụ 2: Kiểm tra chuỗi đối xứng (Palindrome)
 
```python
from collections import deque
 
def la_doi_xung(s):
    dq = deque(s)
    while len(dq) > 1:
        if dq.popleft() != dq.pop():   # so hai dau, thu hep dan
            return False
    return True
 
print(la_doi_xung("radar"))    # True
print(la_doi_xung("python"))   # False
```
 
> **So sánh với kỹ thuật hai con trỏ:** cách này cùng độ phức tạp O(n) như dùng hai con trỏ trái/phải trên chuỗi/mảng. `deque` chỉ giúp code trực quan hơn khi cần "bỏ dần từ hai đầu".
 
---
 
## 3.4 Hàng đợi ưu tiên (priority queue)
 
Module `heapq`, luôn lấy ra phần tử nhỏ nhất trong O(log n).
 
### `heapq`: min-heap có sẵn trong Python
 
**Heap (đống):** cây nhị phân đặc biệt, phần tử nhỏ nhất luôn ở gốc. `heapq` cài đặt heap này trực tiếp trên một list Python.
 
**Độ phức tạp:** `heapify()` O(n); `heappush()`/`heappop()` O(log n), nhanh hơn nhiều so với `sort()` lại toàn bộ mỗi lần cần lấy phần tử nhỏ nhất.
 
```python
import heapq
 
diem = [5, 2, 8, 1, 9, 3]
heapq.heapify(diem)          # bien thanh min-heap tai cho, O(n)
print(diem[0])                # 1 (nho nhat, luon o dinh)
 
heapq.heappush(diem, 0)
print(heapq.heappop(diem))    # 0
```
 
### Ví dụ 1: Top K phần tử lớn nhất
 
```python
import heapq
 
a = [3, 1, 4, 1, 5, 9, 2, 6]
print(heapq.nlargest(3, a))   # [9, 6, 5] - cach nhanh, co san
 
# Tu cai bang min-heap kich thuoc k (khi a rat lon / la luong du lieu)
def top_k_lon_nhat(a, k):
    heap = a[:k]
    heapq.heapify(heap)
    for x in a[k:]:
        if x > heap[0]:
            heapq.heapreplace(heap, x)   # thay phan tu nho nhat
    return sorted(heap, reverse=True)
 
print(top_k_lon_nhat(a, 3))   # [9, 6, 5]
```
 
### Ví dụ 2: Trộn K dãy đã sắp xếp (Merge K Sorted Lists)
 
```python
import heapq
 
def tron_k_day(danh_sach_day):
    return list(heapq.merge(*danh_sach_day))
 
a = [1, 4, 7]
b = [2, 5, 8]
c = [0, 3, 9]
print(tron_k_day([a, b, c]))
# [0, 1, 2, 3, 4, 5, 7, 8, 9]
```
 
> **Ứng dụng thực tế:** đây là bước "trộn" trong thuật toán Merge Sort ngoài (external sort), và cũng là ý tưởng lõi của thuật toán Dijkstra: luôn lấy ra phần tử nhỏ nhất trong nhiều nguồn dữ liệu.
 
---
 
## 3.5 Counter và defaultdict
 
`Counter` hỗ trợ toán tử tập hợp, `defaultdict` tự tạo giá trị mặc định.
 
### `Counter`: cộng, trừ, giao, hợp hai bộ đếm
 
```python
from collections import Counter
 
a = Counter("aabbbc")
b = Counter("abbccc")
 
print(a + b)   # cong don tan suat: {'b': 5, 'a': 3, 'c': 4}
print(a - b)   # tru, bo phan tu <= 0: {'a': 1}
print(a & b)   # giao, lay min moi khoa: {'a': 1, 'b': 2, 'c': 1}
print(a | b)   # hop, lay max moi khoa: {'a': 2, 'b': 3, 'c': 3}
```
 
### `defaultdict`: tự tạo giá trị mặc định khi truy cập khóa mới
 
```python
from collections import defaultdict
 
# dict thuong: phai kiem tra khoa ton tai truoc khi append
ke_thuong = {}
for u, v in [(1,2), (1,3), (2,4)]:
    ke_thuong.setdefault(u, []).append(v)
 
# defaultdict(list): tu tao list rong khi gap khoa moi
ke = defaultdict(list)
for u, v in [(1,2), (1,3), (2,4), (3,4)]:
    ke[u].append(v)
    ke[v].append(u)
 
print(ke[1])   # [2, 3]
print(ke[4])   # [2, 3]   (danh sach ke - chuan bi cho Chuong 5)
```
 
> **Chuẩn bị cho Chương 5:** `defaultdict(list)` là cách phổ biến nhất để biểu diễn danh sách kề (adjacency list) của đồ thị trong Python, sẽ dùng lại liên tục ở Chương 5.
 
---
 
## 3.6 Tìm kiếm nhị phân với bisect
 
Tìm kiếm và chèn phần tử giữ thứ tự trong O(log n).
 
**Điều kiện tiên quyết:** dãy phải đã được sắp xếp.
 
### `bisect_left`, `bisect_right` và `insort`
 
```python
from bisect import bisect_left, bisect_right, insort
 
a = [1, 3, 3, 5, 7, 9]
print(bisect_left(a, 3))    # 1 - vi tri chen TRUOC cac so 3
print(bisect_right(a, 3))   # 3 - vi tri chen SAU cac so 3
 
insort(a, 4)                 # chen 4 vao dung vi tri, giu thu tu
print(a)                     # [1, 3, 3, 4, 5, 7, 9]
```
 
### Ví dụ: Xếp loại điểm số bằng bisect
 
```python
from bisect import bisect
 
def xep_loai(diem):
    nguong = [5, 6.5, 8]                      # ranh gioi cac muc
    xep_hang = ["Yeu", "Trung binh", "Kha", "Gioi"]
    return xep_hang[bisect(nguong, diem)]
 
for d in [3, 5.5, 7, 9]:
    print(d, "->", xep_loai(d))
# 3 -> Yeu   5.5 -> Trung binh   7 -> Kha   9 -> Gioi
```
 
---
 
## 3.7 Segment Tree và Interval Tree
 
Truy vấn max/min/tổng trên đoạn, kể cả khi dữ liệu có cập nhật.
 
### Vì sao cần Segment Tree?
 
**Hạn chế của mảng cộng dồn (Chương 2):** prefix sum trả lời truy vấn tổng đoạn rất nhanh, nhưng khi phần tử trong mảng thay đổi thì phải tính lại toàn bộ O(n), và không hỗ trợ trực tiếp truy vấn min/max trên đoạn.
 
**Segment Tree (cây phân đoạn):** cây nhị phân mà mỗi nút quản lý một đoạn chỉ số. Hỗ trợ cả truy vấn (tổng/min/max trên đoạn) lẫn cập nhật một phần tử, đều trong O(log n).
 
| Tiêu chí | Mảng cộng dồn (prefix sum) | Segment Tree |
| --- | --- | --- |
| Truy vấn tổng đoạn | O(1) | O(log n) |
| Truy vấn min/max đoạn | Không hỗ trợ trực tiếp | O(log n) |
| Cập nhật 1 phần tử | O(n) - tính lại từ đầu | O(log n) |
 
### Cài đặt Segment Tree cho truy vấn max
 
```python
class SegmentTree:
    def __init__(self, a):
        self.n = len(a)
        self.cay = [float("-inf")] * (4 * self.n)
        self._build(a, 1, 0, self.n - 1)
 
    def _build(self, a, nut, trai, phai):
        if trai == phai:
            self.cay[nut] = a[trai]
            return
        giua = (trai + phai) // 2
        self._build(a, nut * 2, trai, giua)
        self._build(a, nut * 2 + 1, giua + 1, phai)
        self.cay[nut] = max(self.cay[nut*2], self.cay[nut*2+1])
 
    def max_doan(self, l, r, nut=1, trai=None, phai=None):
        if trai is None: trai, phai = 0, self.n - 1
        if r < trai or phai < l:
            return float("-inf")           # ngoai doan can hoi
        if l <= trai and phai <= r:
            return self.cay[nut]             # nam gon trong doan hoi
        giua = (trai + phai) // 2
        return max(self.max_doan(l, r, nut*2, trai, giua),
                   self.max_doan(l, r, nut*2+1, giua+1, phai))
```
 
### Cập nhật một phần tử và ví dụ ứng dụng
 
Phương thức `cap_nhat` thuộc lớp `SegmentTree` ở trên:
 
```python
    def cap_nhat(self, vt, gt, nut=1, trai=None, phai=None):
        if trai is None: trai, phai = 0, self.n - 1
        if trai == phai:
            self.cay[nut] = gt
            return
        giua = (trai + phai) // 2
        if vt <= giua: self.cap_nhat(vt, gt, nut*2, trai, giua)
        else: self.cap_nhat(vt, gt, nut*2+1, giua+1, phai)
        self.cay[nut] = max(self.cay[nut*2], self.cay[nut*2+1])
```
 
Ứng dụng:
 
```python
# Ung dung: chieu cao cac toa nha tren mot day pho
toa_nha = [12, 34, 51, 24, 60, 78, 45, 82, 33, 15]
st = SegmentTree(toa_nha)
print(st.max_doan(2, 6))    # toa cao nhat trong doan [2,6] -> 78
 
st.cap_nhat(3, 90)           # toa so 3 vua xay them tang, cao 90
print(st.max_doan(2, 6))    # -> 90
```
 
### Cây khoảng (Interval Tree) khác gì Segment Tree?
 
**Interval Tree (cây khoảng):** lưu trữ một tập hợp các đoạn/khoảng (ví dụ khoảng thời gian họp), trả lời câu hỏi "những khoảng nào giao nhau với một điểm hay một đoạn cho trước". Khác hẳn Segment Tree vốn làm việc trên mảng chỉ số cố định.
 
| Tiêu chí | Segment Tree | Interval Tree |
| --- | --- | --- |
| Dữ liệu lưu trữ | Mảng giá trị số cố định | Tập hợp các đoạn (khoảng) |
| Câu hỏi trả lời | Tổng/min/max trên đoạn chỉ số | Những khoảng nào giao với truy vấn |
| Ứng dụng tiêu biểu | Truy vấn mảng có cập nhật | Lịch họp, đặt phòng, phát hiện xung đột |
 
### Ví dụ thực dụng: gộp các khoảng thời gian chồng lấn
 
```python
def gop_khoang(khoang):
    khoang.sort(key=lambda x: x[0])     # sap xep theo diem bat dau
    ket_qua = [khoang[0]]
    for bat_dau, ket_thuc in khoang[1:]:
        cuoi = ket_qua[-1]
        if bat_dau <= cuoi[1]:            # giao voi khoang lien truoc
            cuoi[1] = max(cuoi[1], ket_thuc)
        else:
            ket_qua.append([bat_dau, ket_thuc])
    return ket_qua
 
lich_hop = [[9, 10], [9.5, 11], [13, 14], [13.5, 15]]
print(gop_khoang(lich_hop))
# [[9, 11], [13, 15]]
```
 
> **Khi nào cần Interval Tree thực sự?** Sắp xếp rồi quét một lượt O(n log n) đủ dùng cho hầu hết bài toán khoảng. Chỉ khi cần truy vấn lặp lại nhiều lần trên một tập khoảng cố định mới cần cây khoảng thực sự. Có thể dùng thư viện `intervaltree` có sẵn trên PyPI thay vì tự cài từ đầu.
 
---
 
## Thảo luận: chọn đúng cấu trúc dữ liệu
 
**Bài toán:** Một hệ thống hỗ trợ khách hàng cần (1) xử lý yêu cầu theo đúng thứ tự gửi đến, nhưng (2) yêu cầu được đánh dấu "khẩn cấp" phải được xử lý ngay lập tức bất kể thứ tự gửi.
 
| Cấu trúc | Vai trò trong hệ thống trên |
| --- | --- |
| `heapq` (priority queue) | Ưu tiên xử lý yêu cầu khẩn cấp trước, bất kể thời điểm gửi đến |
| `deque` (queue) | Giữ đúng thứ tự FIFO cho các yêu cầu cùng mức ưu tiên |
| `Counter` | Thống kê số lượng yêu cầu theo từng loại/mức ưu tiên |
 
---
 
## Tổng kết
 
- **Hàng đợi (`deque`):** FIFO, O(1) hai đầu, thay `list.pop(0)` vốn tốn O(n).
- **Ngăn xếp (list):** LIFO, nền tảng kiểm tra ngoặc hợp lệ, Min Stack.
- **Deque nâng cao:** kỹ thuật "đơn điệu" cho cửa sổ trượt, bài toán đối xứng.
- **`heapq`:** lấy phần tử nhỏ/lớn nhất O(log n), dùng cho Top K, trộn K dãy, Dijkstra.
- **`Counter`/`defaultdict`:** toán tử tập hợp, danh sách kề chuẩn bị cho Chương 5.
- **`bisect`:** tìm kiếm và chèn giữ thứ tự O(log n), dùng cho xếp loại theo ngưỡng.
- **Segment Tree:** truy vấn và cập nhật O(log n). **Interval Tree:** xử lý các khoảng chồng lấn.
 
**Chương tiếp theo:** Chương 4 — Xử lý xâu ký tự: so khớp chuỗi KMP, Rabin-Karp, cấu trúc Trie, ôtômat hữu hạn và ứng dụng xử lý văn bản.
 