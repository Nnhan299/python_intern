def chu_xen_ke(chuoi):
    ket_qua = ""
    index = 0

    for c in chuoi:
        if index % 2 == 0:
            if 'a' <= c <= 'z':
                ket_qua += chr(ord(c) - 32)
            else:
                ket_qua += c
        else:
            if 'A' <= c <= 'Z':
                ket_qua += chr(ord(c) + 32)
            else:
                ket_qua += c
        index += 1

    return ket_qua

chuoi = input("Nhập chuỗi: ")
print("Kết quả:", chu_xen_ke(chuoi))
