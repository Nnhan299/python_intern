def doc_so_3_chu_so(n):
    if n < 100 or n > 999:
        return "Số không hợp lệ"
        
    tram = n // 100
    chuc = (n % 100) // 10
    don_vi = n % 10

    chu_so = ["không", "một", "hai", "ba", "bốn", "năm", "sáu", "bảy", "tám", "chín"]
    ket_qua = chu_so[tram] + " trăm"

    if chuc == 0:
        if don_vi != 0:
            ket_qua += " lẻ"
    elif chuc == 1:
        ket_qua += " mười"
    else:
        ket_qua += " " + chu_so[chuc] + " mươi"

    if don_vi == 1 and chuc > 1:
        ket_qua += " mốt"
    elif don_vi == 5 and chuc > 0:
        ket_qua += " lăm"
    elif don_vi != 0: 
        ket_qua += " " + chu_so[don_vi]

    return ket_qua

so = int(input("Nhập số nguyên có 3 chữ số (Bài 10): "))
print("Đọc là:", doc_so_3_chu_so(so))
