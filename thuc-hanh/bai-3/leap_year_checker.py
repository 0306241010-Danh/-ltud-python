nam = int(input())
nhuan = (nam % 400 == 0) or (nam % 4 == 0 and nam % 100 != 0)
if nhuan:
    print("Năm nhuận")
else:
    print("Không nhuận")

#1900 => Không nhuận
#2000 => Năm nhuận
#2024 => Năm nhuận
#2023 => Không nhuận

#1900: Chia hết cho 4 và 100 nhưng không chia hết cho 400 nên không phải năm nhuận.
#2000: Chia hết cho 400 nên là năm nhuận.
#2024: Chia hết cho 4 nhưng không chia hết cho 100 nên là năm nhuận.
#2023: Không chia hết cho 4 nên không phải năm nhuận.