def phan_tich_lo_hang(tong, loi):
    dat = tong - loi
    ti_le = loi / tong * 100
    return dat, ti_le, ti_le <= 5

tong = int(input("Nhập tổng sản phẩm: "))
loi = int(input("Nhập sản phẩm lỗi: "))

dat, ti_le, kq = phan_tich_lo_hang(tong, loi)

print("Sản phâm đạt:", dat)
print(f"Tỉ lệ lỗi: {ti_le:.2f}%")
print("Đạt yêu cầu" if kq else "Không đạt yêu cầu")
