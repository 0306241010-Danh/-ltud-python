try:
    a = float(input("Nhập cạnh a: "))
    b = float(input("Nhập cạnh b: "))
    c = float(input("Nhập cạnh c: "))

    if a <= 0 or b <= 0 or c <= 0 or a + b <= c or a + c <= b or b + c <= a:
        print("Không hợp lệ ! ")
    elif a == b == c:
        print("Đều")
    else:
        if a >= b and a >= c:
            h = a
            x = b
            y = c
        elif b >= a and b >= c:
            h = b
            x = a
            y = c
        else:
            h = c
            x = a
            y = b

        if abs(h*h - (x*x + y*y)) < 0.0001:
            if a == b or a == c or b == c:
                print("Vuông cân")
            else:
                print("Vuông ")
        elif a == b or a == c or b == c:
            print("Cân")
        else:
            print("Thường ")

except ValueError:
    print("Cần nhập số")