def dem_ky_tu_so(so):
    dem = []
    for ky_tu in so:
        if '0' <= ky_tu <= '9':
            dem.append(ky_tu)
    if len(dem) > 0:
        print(f"Các ký tự số là {len(dem)} : {dem}")
    else:
        print("Không có ký tự số trong chuỗi")
   
    

so = input("Mời bạn nhập chuỗi: ")
dem_ky_tu_so(so)