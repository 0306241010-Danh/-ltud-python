n = int(input("Nhập số nguyên dương: "))
co_cap = False
for a in range(1, n):
    for b in range(1, n):
        if a < b and a + b == n:
            print(a, b)
            co_cap = True
if not co_cap:
    print("không có")