def tao_cau_hoi():
    return 7, 12, 19

def cham_cau_tra_loi(tra_loi, dap_an):
    return 10 if tra_loi == dap_an else 0

a, b, tong = tao_cau_hoi()
print(a, "+", b, "= ?")

tl = int(input("Nhập kết quả: "))
diem = cham_cau_tra_loi(tl, tong)

if diem == 10:
    print("Chính xác!")
else:
    print("Chưa đúng! Đáp án là:", tong)

print("Điểm:", diem)