# Câu 1: Khởi động - Phân loại tình trạng hàng hóa (3 điểm) 
# Viết chương trình giúp thủ kho đánh giá nhanh tình trạng của một mặt hàng.
# Yêu cầu người dùng nhập vào Số lượng tồn kho của mặt hàng đó.
# Áp dụng logic phân loại bằng cấu trúc if/elif/else:
# Nếu Số lượng >= 50: In ra thông báo "Tình trạng: Hàng đầy kho".
# Nếu 10 <= Số lượng < 50: In ra thông báo "Tình trạng: Mức an toàn".
# Nếu Số lượng < 10: In ra thông báo "Tình trạng: Sắp hết hàng, cần báo cá	o nhập thêm".


user_input = int(input('NHAP SO LUONG TON KHO'));
if user_input >= 50:
    print('Tình trạng: Hàng đầy kho')
else:
    if 10<= user_input <50:
        print('Tình trạng: Mức an toàn') 
    else:
        print('Sắp hết hàng, cần báo cáo nhập thêm')

        
