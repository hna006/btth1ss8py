hashtags = []
description = ""
while True:
    print("\n===== HỆ THỐNG KIỂM DUYỆT NỘI DUNG TIKTOK =====")
    print("1. Nhập dữ liệu và xem báo cáo thống kê")
    print("2. Chuẩn hóa tên tài khoản TikTok")
    print("3. Kiểm tra hashtag hợp lệ")
    print("4. Tìm kiếm và thay thế từ khóa trong mô tả video")
    print("5. Thoát chương trình")
    choice = input("Nhập lựa chọn (1-5): ")
    if not choice.isdigit():
        print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5.")
        continue
    choice = int(choice)
    match choice:
        case 1:
            username = input("Tên tài khoản: ").strip()
            if not username:
                print("Tên tài khoản không được rỗng")
                continue
            title = input("Tiêu đề video: ").strip().title()
            description = input("Mô tả video: ").strip()
            if not description:
                print("Mô tả video không được rỗng")
                continue
            hashtags_input = input("Danh sách hashtag (cách nhau bởi dấu phẩy): ")
            hashtags = [h.strip() for h in hashtags_input.split(",") if h.strip()]

            print("\n--- Báo cáo thống kê ---")
            print("Tên tài khoản:", username)
            print("Tiêu đề:", title)
            print("Mô tả:", description)
            print("Độ dài mô tả:", len(description))
            print("Số lượng từ trong mô tả:", len(description.split()))
            print("Danh sách hashtag:", hashtags)
            print("Số lượng hashtag:", len(hashtags))
            print("Mô tả chữ thường:", description.lower())
            print("Mô tả chữ hoa:", description.upper())
        case 2:
            username = input("Tên tài khoản: ").strip()
            if not username:
                print("Tên tài khoản không được rỗng")
            else:
                normalized = "@" + username.lower()
                print("Tên tài khoản chuẩn hóa:", normalized)
        case 3:
            hashtag = input("Nhập hashtag: ").strip()
            if not hashtag:
                print("Hashtag không được rỗng")
            elif not hashtag.startswith("#"):
                print("Hashtag phải bắt đầu bằng ký tự #")
            elif " " in hashtag:
                print("Hashtag không được chứa khoảng trắng")
            elif len(hashtag) < 2:
                print("Hashtag phải có ít nhất 2 ký tự")
            elif not all(c.isalnum() or c == "_" for c in hashtag[1:]):
                print("Hashtag chỉ nên chứa chữ cái, số hoặc dấu gạch dưới")
            else:
                print("Hashtag hợp lệ")
                hashtags.append(hashtag)

        case 4:
            if not description:
                print("Chưa có mô tả video để xử lý")
                continue
            keyword = input("Từ khóa cần tìm: ")
            replacement = input("Từ khóa thay thế: ")
            count = description.count(keyword)
            if count > 0:
                description = description.replace(keyword, replacement)
                print("Mô tả sau khi thay thế:", description)
                print("Số lần từ khóa xuất hiện:", count)
            else:
                print("Không tìm thấy từ khóa trong mô tả")
        case 5:
            print("Thoát chương trình")
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập từ 1-5.")
