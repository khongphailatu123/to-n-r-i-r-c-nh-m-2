# Thêm điều kiện elif nhiet_do < 50 → xử lý "Nước lạnh"
def kiemtra_nuocsoi(nhiet_do):
    if nhiet_do < 50:
        return "Nước lạnh"
    elif nhiet_do < 100:
        return "Nước chưa sôi"
    else:
        return "Nước đã sôi"
