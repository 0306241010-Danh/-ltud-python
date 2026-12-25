m=int(input())
n=int(input())
a=[]
for i in range(n):
    x=int(input())
    a.append(x)
gan_nhat=a[0]
for x in a:
    if abs(x-m)<abs(gan_nhat-m):
        gan_nhat=x
print(gan_nhat)
print(abs(gan_nhat-m))