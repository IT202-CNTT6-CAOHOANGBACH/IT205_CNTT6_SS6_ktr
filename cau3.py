# Câu 3: Nâng cao - Xác thực lệnh xuất kho (3 điểm) 
# Mô phỏng chức năng xuất kho an toàn. Giả sử mặt hàng "Bàn phím cơ" đang có Tồn kho = 100.
# Khai báo biến ton_kho = 100.
# Sử dụng vòng lặp while để yêu cầu thủ kho nhập vào Số lượng muốn xuất.
# Ràng buộc dữ liệu (Validation):
# Nếu số lượng xuất < 0: Báo lỗi "Không được nhập số âm, vui lòng nhập lại!" (Vòng lặp tiếp tục).
# Nếu số lượng xuất > ton_kho: Báo lỗi "Kho không đủ hàng, vui lòng nhập lại!" (Vòng lặp tiếp tục).
# Nếu nhập số lượng hợp lệ (từ 0 đến 100):
# Trừ đi tồn kho hiện tại.
# In ra thông báo "=> Xuất kho thành công!".
# In ra "Tồn kho còn lại: [Số lượng còn]".
# Thoát khỏi vòng lặp (Sử dụng lệnh break).

mechanical_keyboard = 100

while True:
    sell_off_remaining_inventory =int(input('Số lượng muốn xuất.'))
    if sell_off_remaining_inventory <0:
        print('Không được nhập số âm, vui lòng nhập lại!')
        continue;
    else:
        if sell_off_remaining_inventory > mechanical_keyboard:
            print('Kho không đủ hàng, vui lòng nhập lại!')
            continue;
        else:
            print('=> Xuất kho thành công!')   
    mechanical_keyboard -= sell_off_remaining_inventory
    print(f'Tồn kho còn lại: {mechanical_keyboard}')
    break;