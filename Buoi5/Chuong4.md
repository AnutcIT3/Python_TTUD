# Chương 4: Xử lý xâu ký tự
 
**Học phần:** Thuật toán và ứng dụng · Mã học phần IT1.118.2 · 02 tín chỉ
**Đơn vị:** Bộ môn Khoa học máy tính, Khoa Công nghệ thông tin, Trường Đại học Giao thông Vận tải
 
## Mục tiêu
 
Hiểu và cài đặt được các thuật toán so khớp chuỗi kinh điển, biết chọn thuật toán phù hợp cho từng bài toán xử lý văn bản thực tế.
 
| Mục | Nội dung | Số tiết |
| --- | --- | --- |
| 4.1 | So khớp chuỗi: thuật toán KMP | ~0.6 |
| 4.2 | So khớp chuỗi: thuật toán Rabin-Karp | ~0.6 |
| 4.3 | Cấu trúc Trie | ~0.6 |
| 4.4 | So khớp chuỗi bằng ôtômat hữu hạn | ~0.6 |
| 4.5 | Ứng dụng xử lý văn bản | ~0.6 |
 
## Mục lục
 
- [4.1 Thuật toán KMP](#41-thuật-toán-kmp)
- [4.2 Thuật toán Rabin-Karp](#42-thuật-toán-rabin-karp)
- [4.3 Cấu trúc Trie](#43-cấu-trúc-trie)
- [4.4 Ôtômat hữu hạn](#44-ôtômat-hữu-hạn)
- [4.5 Ứng dụng xử lý văn bản](#45-ứng-dụng-xử-lý-văn-bản)
- [Thảo luận](#thảo-luận-chọn-đúng-thuật-toán-so-khớp-chuỗi)
- [Tổng kết](#tổng-kết)
 
---
 
## 4.1 Thuật toán KMP
 
Knuth–Morris–Pratt: tránh so lại những ký tự đã biết chắc khớp.
 
### Vì sao thuật toán so khớp "ngây thơ" chậm?
 
**So khớp ngây thơ (naive):** thử khớp mẫu tại từng vị trí trong văn bản. Khi gặp ký tự sai, lùi lại toàn bộ và thử lại từ vị trí kế tiếp, độ phức tạp xấu nhất O(n·m).
 
**Ý tưởng của KMP:** khi gặp ký tự sai, mẫu đã khớp một đoạn. Dùng bảng **LPS** (Longest Proper Prefix cũng là Suffix) để biết chính xác cần lùi mẫu bao nhiêu, **không** cần lùi lại con trỏ văn bản. Độ phức tạp O(n+m).
 
### Xây dựng bảng LPS (tiền tố = hậu tố dài nhất)
 
```python
def xay_dung_lps(mau):
    m = len(mau)
    lps = [0] * m
    do_dai = 0            # do dai tien to=hau to hien tai
    i = 1
    while i < m:
        if mau[i] == mau[do_dai]:
            do_dai += 1
            lps[i] = do_dai
            i += 1
        elif do_dai > 0:
            do_dai = lps[do_dai - 1]
        else:
            lps[i] = 0
            i += 1
    return lps
 
print(xay_dung_lps("ababcabab"))
# [0, 0, 1, 2, 0, 1, 2, 3, 4]
```
 
### Thuật toán KMP tìm kiếm mẫu trong văn bản
 
```python
def kmp_tim_kiem(van_ban, mau):
    n, m = len(van_ban), len(mau)
    lps = xay_dung_lps(mau)
    ket_qua = []
    i = j = 0                    # i: van ban, j: mau
    while i < n:
        if van_ban[i] == mau[j]:
            i += 1; j += 1
            if j == m:
                ket_qua.append(i - j)   # tim thay 1 vi tri khop
                j = lps[j - 1]
        elif j > 0:
            j = lps[j - 1]        # lui mau theo bang LPS
        else:
            i += 1
    return ket_qua
 
print(kmp_tim_kiem("ababcababab", "abab"))   # [0, 5, 7]
```
 
---
 
## 4.2 Thuật toán Rabin-Karp
 
So sánh giá trị băm (hash) thay vì so từng ký tự.
 
### Ý tưởng: băm cuộn (rolling hash)
 
**Ý tưởng chính:** gán mỗi cửa sổ ký tự trong văn bản một giá trị băm (hash). So khớp mẫu bằng cách so sánh **số** thay vì so từng ký tự, chỉ so ký tự thật khi hai hash trùng nhau (để tránh đụng độ).
 
**Băm cuộn (rolling hash):** khi cửa sổ trượt sang phải 1 ký tự, hash mới được tính từ hash cũ trong O(1), không cần tính lại từ đầu. Độ phức tạp trung bình O(n+m).
 
### Cài đặt Rabin-Karp bằng Python
 
```python
def rabin_karp(van_ban, mau, base=256, mod=10**9+7):
    n, m = len(van_ban), len(mau)
    if m > n: return []
    h = pow(base, m - 1, mod)
    hash_mau = hash_vb = 0
    for i in range(m):                 # tinh hash cua so dau tien
        hash_mau = (hash_mau * base + ord(mau[i])) % mod
        hash_vb = (hash_vb * base + ord(van_ban[i])) % mod
    ket_qua = []
    for i in range(n - m + 1):
        if hash_mau == hash_vb:
            ket_qua.append(i)           # xac nhan lai de tranh dung do
        if i < n - m:
            hash_vb = (hash_vb - ord(van_ban[i]) * h) % mod
            hash_vb = (hash_vb * base + ord(van_ban[i+m])) % mod
    return ket_qua
 
print(rabin_karp("abcxabcdabcdabcy", "abcdabcy"))   # [8]
```
 
> **Lưu ý:** comment trong code nói "xác nhận lại để tránh đụng độ", nhưng đoạn code trên chưa thật sự so sánh chuỗi. Để an toàn, đổi điều kiện thành `if hash_mau == hash_vb and van_ban[i:i+m] == mau:`.
 
### Ứng dụng thực tế của Rabin-Karp
 
- **Phát hiện đạo văn:** băm từng đoạn văn bản để so sánh nhanh với kho tài liệu gốc, không cần so từng ký tự.
- **Tìm chuỗi lặp trong DNA:** tìm các đoạn gene giống nhau trong chuỗi ADN rất dài.
- **Tìm nhiều mẫu cùng lúc:** khi cần tìm hàng nghìn mẫu trong 1 văn bản, chỉ cần so sánh hash trong một tập hợp (`set`), nhanh hơn chạy KMP riêng cho từng mẫu.
 
> **Rủi ro cần lưu ý:** hai chuỗi khác nhau có thể vô tình trùng giá trị hash (đụng độ). Luôn xác nhận lại bằng so sánh trực tiếp chuỗi con trước khi kết luận khớp, như điều kiện `van_ban[i:i+m] == mau`.
 
---
 
## 4.3 Cấu trúc Trie
 
Cây tiền tố, nền tảng của autocomplete và bộ gõ từ điển.
 
### Trie (cây tiền tố) là gì?
 
**Trie:** cây mà mỗi cạnh ứng với một ký tự. Các từ có chung tiền tố sẽ dùng chung một đường đi từ gốc, giúp tìm kiếm/kiểm tra tiền tố rất nhanh.
 
**Độ phức tạp:** chèn/tìm kiếm một từ độ dài L chỉ mất O(L), không phụ thuộc vào số lượng từ đã lưu trong Trie.
 
### Cài đặt lớp Trie: thêm, tìm, kiểm tra tiền tố
 
```python
class TrieNode:
    def __init__(self):
        self.con = {}          # ky tu -> TrieNode con
        self.ket_thuc = False   # co phai cuoi 1 tu hay khong
 
class Trie:
    def __init__(self):
        self.goc = TrieNode()
 
    def them(self, tu):
        nut = self.goc
        for ch in tu:
            if ch not in nut.con:
                nut.con[ch] = TrieNode()
            nut = nut.con[ch]
        nut.ket_thuc = True
 
    def _di_toi(self, s):
        nut = self.goc
        for ch in s:
            if ch not in nut.con: return None
            nut = nut.con[ch]
        return nut
 
    def tim(self, tu):
        nut = self._di_toi(tu)
        return nut is not None and nut.ket_thuc
```
 
### Ứng dụng: gợi ý từ theo tiền tố (Autocomplete)
 
```python
def goi_y(trie, tien_to):
    nut = trie._di_toi(tien_to)
    if nut is None: return []
    ket_qua = []
    def duyet(nut, tu_hien_tai):
        if nut.ket_thuc:
            ket_qua.append(tu_hien_tai)
        for ch, con in nut.con.items():
            duyet(con, tu_hien_tai + ch)
    duyet(nut, tien_to)
    return ket_qua
 
t = Trie()
for tu in ["python", "pytorch", "java", "javascript"]:
    t.them(tu)
 
print(t.tim("python"))       # True
print(goi_y(t, "py"))        # ['python', 'pytorch']
print(goi_y(t, "java"))      # ['java', 'javascript']
```
 
---
 
## 4.4 Ôtômat hữu hạn
 
Đọc văn bản đúng một lượt, không bao giờ lùi lại.
 
### Ý tưởng: máy trạng thái hữu hạn (DFA)
 
**Ôtômat hữu hạn (DFA):** gồm các trạng thái và bảng chuyển δ(trạng thái, ký tự) → trạng thái kế tiếp. Xây bảng chuyển một lần từ mẫu, sau đó chỉ cần đọc văn bản đúng 1 lượt, O(n), không bao giờ phải lùi lại.
 
Bảng chuyển ứng với mẫu `"abc"`:
 
| Trạng thái | δ(·,'a') | δ(·,'b') | δ(·,'c') | Ý nghĩa |
| --- | --- | --- | --- | --- |
| 0 | 1 | 0 | 0 | chưa khớp ký tự nào |
| 1 | 1 | 2 | 0 | đã khớp "a" |
| 2 | 1 | 0 | 3 | đã khớp "ab" |
| 3 (chấp nhận) | 1 | 0 | 0 | đã khớp trọn "abc" |
 
### Cài đặt tìm kiếm bằng bảng chuyển trạng thái
 
```python
# Bang chuyen ung voi mau "abc" (bang o tren)
delta = {
    0: {"a": 1, "b": 0, "c": 0},
    1: {"a": 1, "b": 2, "c": 0},
    2: {"a": 1, "b": 0, "c": 3},
    3: {"a": 1, "b": 0, "c": 0},
}
 
def oto_tim_kiem(van_ban, delta, trang_thai_chap_nhan):
    trang_thai = 0
    ket_qua = []
    for i, ch in enumerate(van_ban):
        trang_thai = delta[trang_thai].get(ch, 0)
        if trang_thai == trang_thai_chap_nhan:
            ket_qua.append(i - trang_thai_chap_nhan + 1)
    return ket_qua
 
print(oto_tim_kiem("xabcyabcz", delta, 3))   # [1, 5]
```
 
> **So với KMP:** ôtômat không bao giờ lùi lại con trỏ văn bản (KMP có lùi con trỏ mẫu qua bảng LPS). Đổi lại, chi phí xây bảng chuyển δ tốn nhiều bộ nhớ hơn khi bảng chữ cái lớn.
 
---
 
## 4.5 Ứng dụng xử lý văn bản
 
Kết hợp các thuật toán đã học vào bài toán thực tế.
 
### Ứng dụng 1: Xây chỉ mục ngược (Inverted Index)
 
```python
from collections import defaultdict
 
def xay_chi_muc_nguoc(cac_van_ban):
    chi_muc = defaultdict(set)
    for id_vb, van_ban in enumerate(cac_van_ban):
        for tu in van_ban.lower().split():
            chi_muc[tu].add(id_vb)
    return chi_muc
 
vb = [
    "Python la ngon ngu lap trinh",
    "Hoc thuat toan bang Python rat thu vi",
    "Java cung la ngon ngu lap trinh",
]
chi_muc = xay_chi_muc_nguoc(vb)
print(chi_muc["python"])    # {0, 1}
print(chi_muc["ngon"])      # {0, 2}
```
 
> **Đây chính là nền tảng của công cụ tìm kiếm:** Google, Elasticsearch... đều dựa trên ý tưởng chỉ mục ngược này để trả lời "tài liệu nào chứa từ X" trong tích tắc, thay vì quét lại toàn bộ kho dữ liệu mỗi lần tìm kiếm.
 
### Ứng dụng 2: Đánh dấu từ khóa trong văn bản
 
```python
# Tai su dung kmp_tim_kiem da cai o muc 4.1
def danh_dau_tu_khoa(van_ban, tu_khoa):
    return kmp_tim_kiem(van_ban.lower(), tu_khoa.lower())
 
vb = "python la ngon ngu lap trinh python de hoc"
vi_tri = danh_dau_tu_khoa(vb, "python")
print(vi_tri)    # [0, 29]
 
# In van ban kem danh dau vi tri khop
for p in vi_tri:
    print(f"Tim thay 'python' tai vi tri {p}")
```
 
> **Lưu ý:** slide gốc ghi kết quả là `[0, 30]`, nhưng chạy thực tế cho `[0, 29]` (chữ "python" thứ hai bắt đầu ở chỉ số 29), nên README ghi theo kết quả chạy.
 
---
 
## Thảo luận: chọn đúng thuật toán so khớp chuỗi
 
**Bài toán:** Một hệ thống chấm bài tự động cần (1) kiểm tra code sinh viên nộp có đạo văn từ bài của bạn khác không, (2) tìm nhanh một từ khóa lỗi cụ thể trong log dài hàng triệu dòng, (3) gợi ý tên hàm khi sinh viên gõ vài ký tự đầu trong trình soạn thảo.
 
| Tác vụ | Thuật toán phù hợp |
| --- | --- |
| Kiểm tra đạo văn | Rabin-Karp: so sánh hash nhanh giữa nhiều đoạn văn bản |
| Tìm từ khóa lỗi trong log dài | KMP: so khớp chính xác 1 mẫu, không cần lùi lại |
| Gợi ý tên hàm khi gõ | Trie: tra cứu theo tiền tố cực nhanh |
 
---
 
## Tổng kết
 
- **KMP:** xây bảng LPS một lần, so khớp trong O(n+m), không bao giờ lùi lại con trỏ văn bản.
- **Rabin-Karp:** so sánh hash thay vì ký tự, mạnh khi cần tìm nhiều mẫu hoặc so sánh nhiều đoạn văn bản.
- **Trie:** tra cứu và kiểm tra tiền tố trong O(L), nền tảng của autocomplete, bộ gõ từ điển.
- **Ôtômat hữu hạn:** đọc văn bản đúng 1 lượt O(n) sau khi xây bảng chuyển trạng thái từ mẫu.
- **Ứng dụng thực tế:** chỉ mục ngược (inverted index) và đánh dấu từ khóa, nền tảng công cụ tìm kiếm.
 
**Chương tiếp theo:** Chương 5 — Đồ thị nâng cao: Disjoint Set/Union-Find, BFS/DFS nâng cao, sắp xếp topo, tô màu đồ thị.
 
