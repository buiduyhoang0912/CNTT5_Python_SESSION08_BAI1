check = "0"
name = ""
title = ""
mota = ""
hastag = []
while check != "5" :
    print(f"+{'='*46}+")
    print(f"|{'HỆ THỐNG QUẢN LÝ NỘI DUNG TIKTOK':^46}|")
    print(f"+{'='*46}+")
    print(f"| {'1. Nhập và phân tích thông tin video':<45}|")
    print(f"| {'2. Chuẩn hóa tên tài khoản':<45}|")
    print(f"| {'3. Kiểm tra tính hợp lệ của hashtag':<45}|")
    print(f"| {'4. Tìm kiếm và thay thế từ khóa trong mô tả':<45}|")
    print(f"| {'5. Thoát chương trình':<45}|")
    print(f"+{'='*46}+")
    check = input("-> Mời bạn chọn chức năng (1-5) : ")
    match check :
        case "1" :
            name_demo = ""
            while name_demo == "" :
                name_demo = input("\nNhập tên tài khoản người đăng video : ").strip()
                if name_demo == "":
                    print("\nTên không được để trống ! Vui lòng nhập lại \n")
            name = name_demo.strip()

            title = input("Nhập tiêu đề video : ").strip()
            
            mota_demo = ""
            while mota_demo == "" :
                mota_demo = input("Nhập mô tả video : ").strip()
                if mota_demo == "":
                    print("\n Mô tả video không được để trống ! Vui lòng nhập lại \n")
            mota = mota_demo.strip()
            a = mota.split()

            hastag_demo = ""
            while hastag_demo == "":
                hastag_demo = input("Nhập danh sách hastag , cách nhau bới dấu phẩy : ")
                if hastag_demo.strip() != "":
                    clean = hastag_demo.replace(" ","")
                    hastag = clean.split(",")
                else : 
                    print("Hastag không được để trống ! Vui lòng nhập lại")

            print("\n=== PHÂN TÍCH VIDEO === \n")
            print(f"Tên tài khoản sau khi loại bỏ khoảng trắng đầu và cuối : {name.strip()}")
            print(f"Tiêu đề sau khi loại bỏ khoảng trắng đầu và cuối, viết hoa chữ cái đầu mỗi từ : {title.strip().title()}")
            print(f"Mô tả sau khi loại bỏ khoảng trắng đầu và cuối : {mota.strip()}")
            print(f"Độ dài mô tả video : {len(mota)}")
            print(f"Số lượng từ trong mô tả video : {len(a)}")
            print(f"Danh sách hashtag sau khi chuẩn hóa khoảng trắng : {hastag}")
            print(f"Số lượng hashtag : {len(hastag)}")
            print(f"Mô tả video được chuyển toàn bộ sang chữ thường : {mota.lower()}")
            print(f"Mô tả video được chuyển toàn bộ sang chữ hoa : {mota.upper()}\n")
        case "2" : 
            print(f"- Tên tài khoản ban đầu : {name}")
            print(f"- Tên tài khoản sau khi được chuẩn hóa : @{name.lower()}\n")
        case "3":
            new_hastag = "" 
            bug = ""
            check = True
            while new_hastag == "" :
                new_hastag = input("Nhập hastag mới : ").strip()
                if new_hastag == "" :
                    print("hastag không được để trống ! Vui lòng nhập lại")
            if new_hastag[0] != "#" :
                bug += "hastag phải bắt đầu bằng #\n"
                check = False 
            if new_hastag.count(" ") > 0 :
                    bug += "hastag không được chưa khoảng trắng\n"
                    check = False
            if len(new_hastag ) < 2 :
                bug += "hastag phải cáo ít nhất 2 kí tự\n"
                check = False 
            if check == True : 
                hastag.append(new_hastag)
                print("Hastag hợp lệ , đã được thêm vào bài đăng")
            else : 
                print(bug)
                print("Vui lòng nhập lại")
        case "4" : 
            tim = input("Nhập từ khóa cần tìm : ")
            if mota.count(tim) == 0 : 
                print("Không tìm thấy từ khóa muốn thay thế")
            else : 
                thaythe = input("Nhập từ khóa muón thay thế : ")
                print(f"Số lần xuấ hiện của {tim} trong mô tả là : {mota.count(tim)}")
                mota_new = mota.replace(tim,thaythe)
                print(f"Mô tả mới là : {mota_new}")
        case "5" :
            print("\n=== CHƯƠNG TRÌNH ĐÃ THÚC ===")
            break 
        case _:
            print("\n Lựa chọn của bạn không hợp lệ ! Vui lòng nhập lại !\n")
