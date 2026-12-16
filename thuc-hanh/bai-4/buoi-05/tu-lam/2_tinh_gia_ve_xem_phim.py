def tinh_gia_ve(tuoi,gia_goc=80000):
    if tuoi < 12:
        return gia_goc * 0.5
    elif tuoi >= 60:
        return gia_goc * 0.7
    else:
        return gia_goc

tuoi=int(input("Nhập tuổi: "))
gia_moi = int(input("Nhập giá góc mới: "))

print("Giá vé mặc định là: ",int(tinh_gia_ve(tuoi)))
print("Giá vé vừa nhập là: ",int(tinh_gia_ve(tuoi,gia_goc=gia_moi)))