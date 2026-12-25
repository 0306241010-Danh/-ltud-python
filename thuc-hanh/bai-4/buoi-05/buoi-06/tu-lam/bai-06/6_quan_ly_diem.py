from hoc_tap.tinh_diem import tinh_trung_binh
from hoc_tap.xep_loai import xep_loai
a = float(input("Nhap diem 1: "))
b = float(input("Nhap diem 2: "))
c = float(input("Nhap diem 3: "))
tb = tinh_trung_binh(a, b, c)
print(f"Diem trung binh: {tb:.2f}")
print("Xep loai:", xep_loai(tb))