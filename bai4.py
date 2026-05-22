def dem_tat_ca_ky_tu(chuoi):
    dem = {}
    for ky_tu in chuoi:
        dem[ky_tu] = dem.get(ky_tu, 0) + 1
        
    print("Số lần xuất hiện của mỗi ký tự:")
    for ky_tu, so_lan in dem.items():
        print(f" - Ký tự {repr(ky_tu)}: {so_lan} lần")

# Chạy thử
chuoi = input("Mời bạn nhập chuỗi: ")
dem_tat_ca_ky_tu(chuoi)