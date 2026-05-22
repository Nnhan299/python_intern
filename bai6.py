def cat_chuoi(ho_ten):
    cuoi = len(ho_ten) - 1
    while cuoi >= 0 and ho_ten[cuoi] == ' ':
        cuoi -= 1
    vi_tri_cach_cuoi = -1
    for i in range(cuoi, -1, -1):
        if ho_ten[i] == ' ':
            vi_tri_cach_cuoi = i
            break

    if vi_tri_cach_cuoi == -1:
        ten = ""
        for i in range(0, cuoi + 1):
            ten += ho_ten[i]
        return ("",ten)
    else:
        ho_lot = ""
        for i in range(0, vi_tri_cach_cuoi):
                ho_lot += ho_ten[i]
        
        ten = ""
        for i in range(vi_tri_cach_cuoi + 1, cuoi + 1):
            ten += ho_ten[i]
    
    return (ho_lot, ten)

ho_ten = input("Nhập họ tên đầy đủ của bạn: ")
ho, ten = cat_chuoi(ho_ten)
print("Họ của bạn là:", ho)
print("Tên của bạn là:", ten)

