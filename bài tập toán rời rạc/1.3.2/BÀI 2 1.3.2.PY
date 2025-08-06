# Viết lại hàm bằng cú pháp ngắn gọn (1 dòng):
def kiemtra_nuocsoi(nhiet_do):
    return "Nước đã sôi" if nhiet_do >= 100 else "Nước chưa sôi"
#  Kiểm tra hàm với giá trị âm (-10)
print(kiemtra_nuocsoi(-10))  # "Nước lạnh"
# Giải thích logic:
# -10 < 50 → điều kiện đầu tiên đúng, nên trả về "Nước lạnh"
# Mặc dù là giá trị không thực tế, nhưng Python vẫn thực hiện so sánh số như bình thường.