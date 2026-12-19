import thoi_gian
tong_so_phut=int(input("Nhập tổng số phút: "))
gio,phut_du=thoi_gian.tach_gio_va_phut(tong_so_phut)
print(f"{gio} Giờ")
print(f"{phut_du} Phút")