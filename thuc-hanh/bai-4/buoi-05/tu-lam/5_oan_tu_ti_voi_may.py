def may_chon():
    return "búa"

def ket_qua(nguoi, may):
    if nguoi == may:
        return "Hòa"
    if (nguoi, may) in [("kéo","bao"), ("búa","kéo"), ("bao","búa")]:
        return "Thắng"
    return "Thua"

nguoi = input("Nhập kéo, búa, bao: ")

if nguoi not in ["kéo","búa","bao"]:
    print("Không hợp lệ")
else:
    may = may_chon()
    print("Máy chọn:", may)
    print(ket_qua(nguoi, may))