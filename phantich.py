

print("========================================")
print(" HỆ THỐNG TIẾP NHẬN SINH HIỆU ")
print("========================================")

ma_benh_nhan = input("Nhập mã bệnh nhân: ")

nhiet_do_str = input("Nhập nhiệt độ cơ thể: ")
nhip_tim_str = input("Nhập nhịp tim: ")


nhiet_do = float(nhiet_do_str)
nhip_tim = int(nhip_tim_str)



print("===== THÔNG TIN SINH HIỆU =====")
print(f"Mã bệnh nhân : {ma_benh_nhan}")
print(f"Nhiệt độ     : {nhiet_do}")
print(f"Nhịp tim     : {nhip_tim}")


print("Kiểu dữ liệu nhiệt độ :", type(nhiet_do))
print("Kiểu dữ liệu nhịp tim :", type(nhip_tim))

print("================================")
print("Chuẩn hóa dữ liệu thành công!")