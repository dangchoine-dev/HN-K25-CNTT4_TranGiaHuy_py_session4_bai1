tong_tien = int(input("Nhap tong tien hoa don ban dau: "))
if tong_tien >= 500000:
    giam_gia = tong_tien * 10 / 100
else:
    giam_gia = 0
khach_phai_tra = tong_tien - giam_gia
print("---- HOA DON THANH TOAN RIKKEI STORE ----")
print("So tien duoc giam gia:", giam_gia, "VND")
print("Tong tien khach phai tra:", khach_phai_tra, "VND")