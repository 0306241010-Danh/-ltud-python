thanh_vien = input().strip()
tra_phi = input().strip()
quan_tri = input().strip()

if thanh_vien not in ["True", "False"] or tra_phi not in ["True", "False"] or quan_tri not in ["True", "False"]:
    print("Dữ liệu không hợp lệ.")
else:
    thanh_vien = thanh_vien == "True"
    tra_phi = tra_phi == "True"
    quan_tri = quan_tri == "True"

    if (thanh_vien and tra_phi) or quan_tri:
        print("Truy cập được phép")
    else:
        print("Không được phép truy cập")
