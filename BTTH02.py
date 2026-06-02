songs_playlist = []

while True:
    print("""\n===== MENU QUẢN LÝ DANH SÁCH PHÁT =====
1. Thêm bài hát vào danh sách phát
2. Xem danh sách phát
3. Xóa bài hát khỏi danh sách
4. Sắp xếp và trích xuất danh sách
5. Thoát chương trình""")
    choice = input("Nhập lựa chọn của bạn: ")

    match choice:
        case "1":
            while True:
                print("""\n--- THÊM BÀI HÁT ---
1. Thêm bài hát vào danh sách phát
2. Xem danh sách phát""")
                choice_case = input("Nhập lựa chọn: ")
                song_name = input("Nhập tên bài hát: ")

                match choice_case:
                    case "1":
                        songs_playlist.append(song_name)
                        print(f"Thêm thành công! Số lượng bài hát hiện tại trong playlist: {len(songs_playlist)}")
                        break

                    case "2":
                        while True:
                            position = int(input("Nhập vị trí muốn chèn: "))
                            if position < 0 or position >= len(songs_playlist):
                                print("Vị trí không hợp lệ.")
                            else: break
                        songs_playlist.insert(position, song_name)
                        print(f"Thêm thành công! Số lượng bài hát hiện tại trong playlist: {len(songs_playlist)}")
                        break

                    case _:
                        print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")
        case "2":
            if len(songs_playlist) == 0:
                print("Danh sách phát hiện đang trống!")
                continue
            print("\n--- DANH SÁCH PHÁT ---")
            for index, song in enumerate(songs_playlist, start=1):
                print(f"{index}. {song}")
            print(f"\nTổng số bài hát: {len(songs_playlist)}")

        case "3":
            if len(songs_playlist) == 0:
                print("Danh sách phát hiện đang trống!")
                continue
            while True:
                found = False
                print("""\n--- XÓA BÀI HÁT ---
1. Xóa theo tên bài hát
2. Xóa theo số thứ tự""")
                choice_case = input("Nhập lựa chọn: ")

                match choice_case:
                    case "1":
                        song_name = input("Nhập tên bài hát: ")
                        for i in range(len(songs_playlist)):
                            if song_name == songs_playlist[i]:
                                del songs_playlist[i]
                                print(f"Đã xóa bài hát {song_name} khỏi danh sách")
                                found = True
                                break
                        if found == False: 
                            print("Không tìm thấy bài hát trong danh sách phát.")
                            continue
                        break

                    case "2":
                        while True:
                            position = int(input("Nhập vị trí muốn xóa: "))
                            if position < 0 or position >= len(songs_playlist):
                                print("Vị trí không hợp lệ.")
                            else: break
                        del songs_playlist[position]
                        print(f"Đã xóa bài hát {songs_playlist[position]} khỏi danh sách")
                        break

                    case _:
                        print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")

        case "4":
            if len(songs_playlist) == 0:
                print("Danh sách phát hiện đang trống!")
                continue
            while True:
                print("""\n--- SẮP XẾP VÀ TRÍCH XUẤT DANH SÁCH ---
1. Sắp xếp danh sách phát theo bảng chữ cái A-Z
2. Hiển thị 3 bài hát đầu tiên""")
                choice_case = input("Nhập lựa chọn: ")

                match choice_case:
                    case "1":
                        songs_playlist.sort(key=str.lower)
                        print("\nDanh sách sau khi sắp xếp:")
                        for song in songs_playlist:
                            print(song)
                        break

                    case "2":
                        print("\nBa bài hát đầu tiên:")
                        for song in songs_playlist[:3]:
                            print(song)
                        break

                    case _:
                        print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")

        case "5":
            print("Cảm ơn bạn đã sử dụng dịch vụ. Tạm biệt!")
            break

        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập số nguyên")