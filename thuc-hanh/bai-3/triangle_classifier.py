a = int(input())
b = int(input())
c = int(input())
if a > 0 and b > 0 and c > 0 and a + b > c and a + c > b and b + c > a:
    if a == b == c:
        print("Đều")
    elif a**2 + b**2 == c**2 or a**2 + c**2 == b**2 or b**2 + c**2 == a**2:
        print("Vuông")
    elif a == b or b == c or a == c:
        print("Cân")
    else:
        print("Thường")
else:
    print("Không hợp lệ")
    #1,2,3: không hợp lệ
    #0,3,3: Không hợp lệ
    #3,3,3: Đều
    #3,3,4: Cân
    #4,5,6: Thường