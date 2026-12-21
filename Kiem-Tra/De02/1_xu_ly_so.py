try:
    n=int(input("Nhập số nguyên dương có 3 chữ số: "))
    if n<100 or n>999:
        print("Dữ liệu không hợp lệ!")
    else:
        print(n)
        a=str(n)
        tong=0
        dao=0
        for i in a:
            tong+=int(i)
            dao=dao*10*int(i)
        print(tong)
        print(dao)
        print(len(a))
        print(n==dao)
        arm=0
        for i in a:
            arm+=int(i)**len(a)
        print(arm==n)
except:
    print("Dữ liệu không hợp lệ!")