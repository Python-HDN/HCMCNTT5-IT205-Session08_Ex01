global_username = ""
global_title = ""
global_video_desc = ""
global_hashtags = []

def main():
    global global_username
    global global_title
    global global_video_desc
    global global_hashtags

    while True:
        print("\n" + "="*45)
        print("|     HỆ THỐNG QUẢN LÝ NỘI DUNG TIKTOK      |")
        print("="*45)
        print("| 1. Nhập và phân tích thông tin video      |")
        print("| 2. Chuẩn hóa tên tài khoản                |")
        print("| 3. Kiểm tra hashtag hợp lệ                |")
        print("| 4. Tìm kiếm và thay thế từ khóa trong mô tả|")
        print("| 5. Thoát chương trình                     |")
        print("="*45)
        
        user_choice = input("> Mời bạn chọn chức năng (1-5): ").strip()
        
        if not user_choice.isdigit():
            print("Loi: Lua chon khong phai la so hop le. Vui long nhap lai!")
            continue
            
        choice = int(user_choice)
        if choice < 1 or choice > 5:
            print("Loi: Lua chon khong nam trong khoang tu 1 den 5. Vui long nhap lai!")
            continue
            
        if choice == 1:
            print("\n--- Chuc nang 1: Nhap du lieu va xem bao cao thong ke ---")
            input_user = input("Nhập tên tài khoản người đăng: ")
            input_title = input("Nhập tiêu đề video: ")
            input_desc = input("Nhập mô tả video: ")
            input_tags = input("Nhập danh sách hashtag (cách nhau bởi dấu phẩy): ")
            
            if not input_user or input_user.isspace():
                print("\nTen tai khoan khong duoc rong")
                continue
                
            if not input_desc or input_desc.isspace():
                print("\nMo ta video khong duoc rong")
                print("va khong thuc hien thong ke tren mo ta rong.")
                continue
                
            global_username = input_user
            global_title = input_title
            global_video_desc = input_desc
            
            global_hashtags = [tag.strip() for tag in input_tags.split(",") if tag.strip()]
            
            print("\nBAO CAO THONG KE CHI TIET VIDEO:")
            print(f"+ Tên tài khoản (loại bỏ khoảng trắng đầu/cuối): '{global_username.strip()}'")
            print(f"+ Tiêu đề sau khi chuẩn hóa: '{global_title.strip().title()}'")
            print(f"+ Mô tả sau khi loại bỏ khoảng trắng đầu/cuối: '{global_video_desc.strip()}'")
            print(f"+ Độ dài mô tả video: {len(global_video_desc)} ký tự")
            
            word_count = len(global_video_desc.split())
            print(f"+ Số lượng từ trong mô tả video: {word_count} từ")
            
            print(f"+ Danh sách hashtag sau khi chuẩn hóa khoảng trắng: {global_hashtags}")
            print(f"+ Số lượng hashtag: {len(global_hashtags)}")
            print(f"+ Mô tả video được chuyển toàn bộ sang chữ thường: '{global_video_desc.lower()}'")
            print(f"+ Mô tả video được chuyển toàn bộ sang chữ hoa: '{global_video_desc.upper()}'")

        elif choice == 2:
            print("\n--- Chuc nang 2: Chuan hoa ten tai khoan TikTok ---")
            if not global_username:
                print("Canh bao: Vui long chay Chuc nang 1 de nhap du lieu truoc!")
                continue
                
            print(f"Input: \"{global_username}\"")
            clean_name = global_username.strip().lower()
            if not clean_name.startswith("@"):
                clean_name = "@" + clean_name
                
            print(f"Output: \"{clean_name}\"")

        elif choice == 3:
            print("\n--- Chuc nang 3: Kiem tra hashtag hop le ---")
            if not global_username:
                print("Canh bao: Vui long chay Chuc nang 1 de khoi tao video truoc!")
                continue
                
            new_tag = input("Nhập một hashtag mới cần kiểm tra: ").strip()
            
            if not new_tag:
                print("Loi: Hashtag khong duoc rong!")
                continue
            elif not new_tag.startswith("#"):
                print("Loi: Hashtag phai bat dau bang ky tu #")
                continue
            elif " " in new_tag:
                print("Loi: Hashtag khong duoc chua khoang trang")
                continue
            elif len(new_tag) < 2:
                print("Loi: Hashtag phai co it nhat 2 ky tu, bao gom ca ky tu #")
                continue
            
            body_tag = new_tag[1:]
            if not body_tag.replace("_", "").isalnum():
                print("Loi: Hashtag chi nen su dung chu cai, chu so hoac dau gach duoi sau ky tu #")
                continue
                
            print("Hashtag hop le")
            global_hashtags.append(new_tag)
            print(f"-> Sau do them Hashtag vao trong danh sach Hashtag hien tai cua video.")
            print(f"Danh sách hashtag mới của video: {global_hashtags}")

        elif choice == 4:
            print("\n--- Chuc nang 4: Tim kiem va thay the tu khoa trong mo ta video ---")
            if not global_video_desc:
                print("Canh bao: Vui long chay Chuc nang 1 de nhap mo ta video truoc!")
                continue
                
            search_term = input("Nhập từ khóa cần tìm: ")
            replace_term = input("Nhập từ khóa thay thế: ")
            
            if search_term in global_video_desc:
                match_count = global_video_desc.count(search_term)
                updated_desc = global_video_desc.replace(search_term, replace_term)
                global_video_desc = updated_desc
                
                print(f"\nTim thay tu khoa! Thuc hien thay the bang tu khoa moi:")
                print(f"+ Hiển thị mô tả sau khi thay thế: '{global_video_desc}'")
                print(f"+ Hiển thị số lần từ khóa cần tìm xuất hiện trong mô tả: {match_count} lần")
            else:
                print("\nLoi: Khong tim thay tu khoa can tim trong mo ta video.")

        elif choice == 5:
            print("\nThoat chuong trinh")
            print("Cam on ban da su dung He thong kiem duyet noi dung TikTok!")
            break

if __name__ == "__main__":
    main()