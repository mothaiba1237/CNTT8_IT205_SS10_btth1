cart_items = [
         ["P001", "Dien thoai iPhone 15", 1, 25000000],
         ["P002", "Op lung Silicon", 2, 150000]
]

while True:
    print("===========SHOPEE CART MANAGEMENT SYSTEM===========")
    print("1. Xem chi tiết giỏ hàng & Tính tổng tiền")
    print("2. Thêm sản phẩm mới / Cộng dồn số lượng")
    print("3. Cập nhật số lượng của một sản phẩm")
    print("4. Xóa sản phẩm của giỏ hàng")
    print("5. Thoát chương trình")
    print("===================================================")

    choice = input("Mời bạn chọn chức năng (1-5): ")

    if choice == "1":
        if len(cart_items) == 0:
            print("giỏ hàng đang trống!")
            continue

        total_money = 0
        total_quantity = 0

        print("CHI TIẾT GIỎ HÀNG\n")
        print("-" * 84)
        print(f"{'STT':<4}| "
              f"{'Mã sản phẩm':<12}| "
              f"{'Tên sản phẩm':<26}| "
              f"{'SL':<3}| "
              f"{'Đơn giá':<16}| "
              f"{'Thành tiền':<12}|")
        print("-" * 84)

        for i in range(len(cart_items)):
            pro_id = cart_items[i][0]
            pro_name = cart_items[i][1]
            quantity = cart_items[i][2]
            price = cart_items[i][3]
            amount = quantity * price
            total_quantity += quantity
            total_money += amount

            print(f"{i + 1:<4}| "
              f"{pro_id:<12}| "
              f"{pro_name:<26}| "
              f"{quantity:<3}| "
              f"{str(format(price, ',') + 'đ'):<16}| "
              f"{str(format(amount, ',') + 'đ'):<12}|")
        print("-" * 84)
        print("=> Tổng số lượng sản phẩm trong giỏ: ",total_quantity)
        print(f"=> TỔNG TIỀN THANH TOÁN: {total_money:,}đ")

    elif choice == "2":
        pro_id = input("Nhập mã sản phẩm: ")
        pro_name = input("Nhập tên sản phẩm: ")
        quantity = int(input("Nhập số lượng sản phẩm: "))
        price = int(input("Nhập đơn giá: "))

        if quantity <= 0:
            print("số lượng phải lớn hơn 0!")
            continue
        if price < 0:
            print("đơn giá không được âm!")
            continue
        check = False
        for i in cart_items:
            if i[0] == pro_id:
                i[2] += quantity
                check = True
                print("Đã cộng dồn số lượng sản phẩm!")
                break
        if check == False:
            cart_items.append([pro_id, pro_name, quantity, price])
            print("Thêm thành công!")

    elif choice == "3":

        product_id = input("Nhập mã sản phẩm cần cập nhật: ")
        new_quantity = int(input("Nhập số lượng mới: "))

        if new_quantity <= 0:
            print("Số lượng phải lớn hơn 0!")
            continue

        found = False

        for item in cart_items:
            if item[0] == product_id:
                item[2] = new_quantity
                found = True
                print("Cập nhật số lượng thành công.")
                break

        if found == False:
            print("Mã sản phẩm không tồn tại trong giỏ hàng.")

    elif choice == "4":

        product_id = input("Nhập mã sản phẩm cần xóa: ")

        found = False

        for item in cart_items:

            if item[0] == product_id:
                cart_items.remove(item)
                found = True
                print("Xóa sản phẩm thành công.")
                break

        if found == False:
            print("Mã sản phẩm không tồn tại trong giỏ hàng.")

    elif choice == "5":
        print("Thoát chương trình!")
        break

    else:
        print("Phải chọn chức năng (1-5)!")