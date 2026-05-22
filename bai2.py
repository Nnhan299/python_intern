def dao_nguoc_tu(chuoi):
    # Cắt chuỗi thành danh sách các từ dựa trên khoảng trắng
    danh_sach_tu = chuoi.split()
    # Đảo ngược danh sách các từ ([::-1] là cú pháp đảo ngược list trong Python)
    tu_dao_nguoc = danh_sach_tu[::-1]
    # Nối các từ lại với nhau
    return " ".join(tu_dao_nguoc)

# Chạy thử
chuoi = input("Mời bạn nhập chuỗi: ")
print("Kết quả: ", dao_nguoc_tu(chuoi))
# Kết quả: python ngu ngon bang trinh lap