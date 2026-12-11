try:
    a = float(input("Nhap canh a: "))
    b = float(input("Nhap canh b: "))
    c = float(input("Nhap canh c: "))

    if a > 0 and b > 0 and c > 0 and a + b > c and a + c > b and b + c > a:
        print("Hop le")
    else:
        print("Khong hop le")

except ValueError:
    print("Can nhap so")