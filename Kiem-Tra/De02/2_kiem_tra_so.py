import math
def la_so_chinh_phuong(n):
    if n<0:
        return False
    return int(math.sqrt(n))**2==n
def la_so_nguyen_to(n):
    if n<2 or n>100:
        return False
    
    for  i in range(2, n):
        if n%i==0:
            return False
    return True

n=int(input("Nhập số nguyên dương n: "))
print(la_so_chinh_phuong(n))
print(la_so_nguyen_to(n))