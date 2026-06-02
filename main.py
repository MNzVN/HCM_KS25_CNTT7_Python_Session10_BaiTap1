cart_items = [
    ["P001", "Dien thoai iPhone 15", 1, 25000000],
    ["P002", "Op lung Silicon", 2, 150000]
]

while True:
    print("\n--- SHOPEE CART MANAGEMENT CLI ---")
    print("1. Xem chi tiết giỏ hàng và Tổng tiền")
    print("2. Thêm sản phẩm mới hoặc Tăng số lượng")
    print("3. Cập nhật số lượng sản phẩm")
    print("4. Xóa sản phẩm khỏi giỏ hàng")
    print("5. Thoát chương trình")
    
    choice = input("Nhập lựa chọn của bạn (1-5): ")
    
    if choice == "1":
        if not cart_items:
            print("Giỏ hàng hiện tại đang trống.")
        else:
            print(f"{'Mã SP':<10}{'Tên Sản Phẩm':<25}{'Số lượng':<12}{'Đơn giá (VND)':<15}")
            
            total_quantity = 0
            total_amount = 0
            
            for item in cart_items:
                print(f"{item[0]:<10}{item[1]:<25}{item[2]:<12}{item[3]:<15,}")
                total_quantity += item[2]
                total_amount += item[2] * item[3]
                
            print("-" * 70)
            print(f"Tổng số lượng sản phẩm: {total_quantity}")
            print(f"Tổng tiền toàn bộ giỏ hàng: {total_amount:,} VND")
            print("="*70)
            
    elif choice == "2":
        product_id = input("Nhập mã sản phẩm: ")
        product_name = input("Nhập tên sản phẩm: ")
        
        qty_input = input("Nhập số lượng: ")
        price_input = input("Nhập đơn giá: ")
        
        if not qty_input.isdigit() or not price_input.isdigit():
            print("Lỗi: Số lượng và đơn giá phải là số nguyên dương!")
            continue
            
        qty = int(qty_input)
        price = int(price_input)
        
        if qty <= 0 or price < 0:
            print("Lỗi: Số lượng phải > 0 và đơn giá phải >= 0!")
            continue
            
        found = False
        for item in cart_items:
            if item[0] == product_id:
                item[2] += qty
                found = True
                print(f"Đã cộng dồn {qty} sản phẩm vào mã {product_id}.")
                break
                
        if not found:
            cart_items.append([product_id, product_name, qty, price])
            print("Đã thêm mới sản phẩm vào giỏ hàng thành công.")
            
    elif choice == "3":
        product_id = input("Nhập mã sản phẩm cần cập nhật: ")
        
        found = False
        for item in cart_items:
            if item[0] == product_id:
                found = True
                new_qty_input = input("Nhập số lượng mới: ")
                
                if not new_qty_input.isdigit():
                    print("Lỗi: Số lượng phải là số nguyên dương!")
                    break
                    
                new_qty = int(new_qty_input)
                if new_qty <= 0:
                    print("Lỗi: Số lượng phải lớn hơn 0!")
                    break
                    
                item[2] = new_qty
                print(f"Cập nhật số lượng mới cho mã {product_id} thành công.")
                break
                
        if not found:
            print("Mã sản phẩm không tồn tại trong giỏ hàng.")
            
    elif choice == "4":
        product_id = input("Nhập mã sản phẩm muốn xóa: ")
        
        found = False
        for i in range(len(cart_items)):
            if cart_items[i][0] == product_id:
                cart_items.pop(i)
                found = True
                print(f"Đã xóa hoàn toàn sản phẩm {product_id} khỏi giỏ hàng.")
                break
                
        if not found:
            print("Mã sản phẩm không tồn tại trong giỏ hàng.")
            
    elif choice == "5":
        print("Cảm ơn bạn đã sử dụng hệ thống Shopee Cart Management CLI!")
        break
        
    else:
        print("Lựa chọn không hợp lệ! Vui lòng nhập số từ 1 đến 5.")