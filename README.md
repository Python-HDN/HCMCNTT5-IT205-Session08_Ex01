pseudocode
KHỞI TẠO list_hashtag_global = []
KHỞI TẠO mo_ta_global = ""

VÒNG LẶP VÔ HẠN (True):
    HIỂN_THỊ Menu gồm 5 chức năng
    NHẬP lua_chon từ bàn phím
    
    // Xử lý lỗi nhập menu (Bẫy 3 & 4)
    NẾU lua_chon không phải là số HOẶC không nằm trong khoảng [1, 5] THÌ:
        HIỂN_THỊ "Lựa chọn không hợp lệ, vui lòng nhập lại."
        TIẾP_TỤC vòng lặp (continue)
        
    NẾU lua_chon == 1 THÌ:
        NHẬP tai_khoan, tieu_de, mo_ta, chuoi_hashtag
        // Bẫy 1 & 2: Kiểm tra rỗng
        NẾU tai_khoan trống HOẶC mo_ta trống THÌ:
            HIỂN_THỊ báo lỗi tương ứng
            TIẾP_TỤC vòng lặp
            
        Xử lý và hiển thị thông số chuỗi (strip, title, len, split, count, lower, upper)
        LƯU TRỮ mo_ta vào mo_ta_global và các hashtag vào list_hashtag_global
        
    NẾU lua_chon == 2 THÌ:
        ... (Thực hiện thêm '@' và lower_case)
        
    NẾU lua_chon == 3 THÌ:
        ... (Kiểm tra 5 điều kiện của hashtag bằng các hàm chuỗi và isalnum)
        
    NẾU lua_chon == 4 THÌ:
        ... (Sử dụng hàm count() và replace() trên mo_ta_global)
        
    NẾU lua_chon == 5 THÌ:
        HIỂN_THỊ "Thoát chương trình"
        THOÁT vòng lặp (break)
