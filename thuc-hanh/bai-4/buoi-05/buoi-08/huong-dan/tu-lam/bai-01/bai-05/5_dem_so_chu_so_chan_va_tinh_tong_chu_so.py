def thong_ke_chu_so(n):
    if n == 0:
        return 1, 0
    dem_chan = 0
    tong = 0
    while n > 0:
        chu_so = n % 10
        tong += chu_so
        if chu_so % 2 == 0:
            dem_chan += 1
        n //= 10
    return dem_chan, tong
n = int(input())
dem_chan, tong = thong_ke_chu_so(n)
print(dem_chan)
print(tong)