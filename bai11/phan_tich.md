1. Phan tich Input/Output
1.1. digits_value(digits)
- Input: mot chuoi (str) chi gom cac ky tu so tu 0 den 9.
- Output: so nguyen (int) neu chuoi hop le; tra ve None neu chuoi rong, khong phai chuoi hoac co ky tu khong phai chu so.

1.2. parse_amount(text)
- Input: chuoi (str) nguoi dung nhap.
- Output: so nguyen neu dinh dang hop le; nguoc lai tra ve None.
- Quy tac: bo khoang trang hai dau; cho phep mot chu đ o cuoi; dau cham chi duoc dung de tach hang nghin.

1.3. total_amounts(texts)
- Input: danh sach (list) cac chuoi tien.
- Output: bo (tuple) gom tong cac dong hop le va so dong khong hop le.

2. Thiet ke de quy

1. Truong hop co so: neu chuoi rong thi tra ve None. Trong ham phu, khi dang o vi tri dau tien (index == 0), kiem tra va tra ve gia tri cua chu so dau tien.
2. Cach ghep: gia tri cua tien to duoc nhan 10, sau do cong gia tri chu so hien tai: previous_value 10 + digit.

3. Tien ve co so: moi lan goi giam index di 1, nen cuoi cung den index == 0.

Cac loi goi di xuong:
- read_at(2): can doc tien to "30" va chu so tai vi tri 2 la "5".
- read_at(1): can doc tien to "3" va chu so tai vi tri 1 la "0".
- read_at(0): doc "3", tra ve 3.

4. So sanh cach bo chu so cuoi va bo chu so dau
- Bo chu so cuoi: lay gia tri cua tien to, nhan 10 roi cong chu so cuoi. Cong thuc: value(prefix) * 10 + last_digit. Cach nay tu nhien voi de quy va khong can thong tin bo sung.
- Bo chu so dau: neu muon ghep theo thu tu tu trai sang phai, can biet so chu so con lai hoac luy thua 10 tuong ung de dat chu so dau vao dung hang. Neu khong co thong tin do, chi biet gia tri phan con lai la chua du de ghep dung.
5. Bo du lieu thu
Ket qua mong doi duoc tinh tay truoc khi chay. Cot ket qua chay that la ket qua khi chay python kiem_tra.py voi code trong doc_so_tien.py.

6. Do phuc tap
Goi d la so chu so cua mot so tien va n la so dong.
- digits_value: O(d) thoi gian. Ham phu moi lan xu ly mot vi tri, khong tao chuoi con.
- parse_amount: O(d) thoi gian de kiem tra cac nhom va doc cac ky tu.
- total_amounts: O(n) lan goi de quy; moi dong goi parse_amount toi da O(d), nen tong thoi gian la O(n*d).
- Bo nho de quy: O(d) cho digits_value; O(n) cho total_amounts.