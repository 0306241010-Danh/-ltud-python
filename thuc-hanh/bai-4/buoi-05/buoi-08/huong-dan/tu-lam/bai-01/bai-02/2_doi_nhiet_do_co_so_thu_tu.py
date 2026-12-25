n=int(input("Nhập n: "))
ds=list(map(lambda c:c*9/5+32,range(0,n*5,5)))
for i,f in enumerate(ds,1):
    print(i,f"{f:.1f}")