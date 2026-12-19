def tinh_phi(so_gio):
    if so_gio == 0:
        return 0
    elif so_gio > 0:
       return 5000+(so_gio-1)*2000
    else:
       print("Số giờ không hợp lệ!")