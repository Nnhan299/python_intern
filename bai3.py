def ky_tu_nhieu_nhat(chuoi):
    chuoi = chuoi.replace(" ", "")
    
    dem = {}
    for ky_tu in chuoi:
        dem[ky_tu] = dem.get(ky_tu, 0) + 1
        
    max_ky_tu = max(dem, key=dem.get)
    return max_ky_tu, dem[max_ky_tu]

# Chạy thử
chuoi = input("Mời bạn nhập chuỗi: ")
ky_tu, so_lan = ky_tu_nhieu_nhat(chuoi)
print(f"Kết quả: Ký tự '{ky_tu}' xuất hiện nhiều nhất với {so_lan} lần.")