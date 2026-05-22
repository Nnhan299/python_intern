def in_hoa_dau_tu(chuoi):
    ket_qua = ""
    tu_moi = True 

    for c in chuoi:
        if c == " ":
            ket_qua += c
            tu_moi = True 
        else:
            if tu_moi == True:
                if 'a' <= c <= 'z':
                    ket_qua += chr(ord(c) - 32)
                else:
                    ket_qua += c
                tu_moi = False  
            else:
                if 'A' <= c <= 'Z':
                    ket_qua += chr(ord(c) + 32)
                else:
                    ket_qua += c

    return ket_qua

chuoi = input("Nhập chuỗi: ")
print("Kết quả:", in_hoa_dau_tu(chuoi))
