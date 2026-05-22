def kiem_tra_doi_xung(chuoi):
    trai = 0
    phai = len(chuoi) - 1

    while trai < phai:
        if chuoi[trai] != chuoi[phai]:
            return False
        
        trai += 1
        phai -= 1

    return True 

chuoi = input("Nhập chuỗi để kiểm tra: ")
if kiem_tra_doi_xung(chuoi):
    print("Đây là chuỗi đối xứng.")
else:
    print("Đây không phải là chuỗi đối xứng.")
    
