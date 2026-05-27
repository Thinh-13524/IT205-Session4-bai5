i = 1
total_revenue =0
large_invoice = 0
count = 0
while True:
    value_invoice = int(input(f"Khách hàng {i} - Nhập giá trị hóa đơn: "))
    total_revenue += value_invoice
    count+=1
    i+=1
    if value_invoice > 1000000:
        large_invoice +=1
    your_choice = input("Có muốn nhập tiếp không? (C/K): ")
    if your_choice == "K" or your_choice == "k":
       break
if count > 0:
    percent = (large_invoice/count)*100
else :
    percent = 0

print("Tổng số hóa đơn đã xử lý: ",count)
print("Tổng doanh thu ngày hôm nay ", total_revenue)
print("Số hóa đơn lớn hơn (>= 1,000,000 VND): ",large_invoice)
print("Tỷ lệ hóa đơn lớn: ", percent, "%")