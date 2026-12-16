def tinh_diem_trung_binh(diem_1,diem_2,diem_3):
    return (diem_1 + diem_2 + diem_3) / 3

def du_dieu_kien(diem_1,diem_2,diem_3):
    tb=tinh_diem_trung_binh(diem_1,diem_2,diem_3)
    return tb >= 5 and diem_1 >=3 and diem_2 >= 3 and diem_3 >= 3

diem_1=float(input("Nhập điểm thứ nhất: "))
diem_2=float(input("Nhập điểm thứ hai: "))
diem_3=float(input("Nhập điểm thứ ba: "))
tb=tinh_diem_trung_binh(diem_1,diem_2,diem_3)
print(f"Điểm trung bình là: {tb:.2f}")
print("Đạt" if du_dieu_kien(diem_1,diem_2,diem_3)else "Chưa đạt")