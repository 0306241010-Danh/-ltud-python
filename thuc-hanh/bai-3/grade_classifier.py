diem = float(input())
if not (0 <= diem <= 100):
    print("Điểm không hợp lệ")
elif diem >= 90:
    print("Xuất sắc")
elif diem >= 80:
    print("Giỏi")
elif diem >= 70:
    print("Khá")
elif diem >= 50:
    print("Trung bình")
else:
    print("Yếu")

#Điểm 95 phải được xét ở nhánh >= 90 trước khi đến các mốc thấp hơn vì thỏa điểu kiện if not và elif nên kết quả sẽ xuất trong elif và ngược lại.
