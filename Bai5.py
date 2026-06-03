product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5,
        "returned": 1,
        "discount": 0
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3,
        "returned": 0,
        "discount": 10
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7,
        "returned": 1,
        "discount": 15
    }
]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ GIAO DỊCH CỬA HÀNG YODY =====")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Bán sản phẩm cho khách hàng")
    print("3. Xử lý đổi trả sản phẩm")
    print("4. Áp dụng giảm giá cho sản phẩm")
    print("5. Nhập thêm hàng vào kho cửa hàng")
    print("6. Thoát chương trình")
    print("====================================================")
    
    choice = input("Mời bạn chọn chức năng (1-6): ").strip()

    if choice not in ['1', '2', '3', '4', '5', '6']:
        print("\nLựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    if choice == '1':
        print("\nDanh sách sản phẩm hiện tại:")
        if len(product_list) == 0:
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            for index, item in enumerate(product_list):
                if item["quantity"] == 0:
                    status = "Hết hàng"
                elif item["quantity"] <= 5:
                    status = "Sắp hết hàng"
                else:
                    status = "Còn hàng"
                
                print(f"{index + 1}. Mã SP: {item['product_id']} | Tên: {item['product_name']} | Giá: {item['price']} | Tồn kho: {item['quantity']} | Đã bán: {item['sold']} | Đổi trả: {item['returned']} | Giảm giá: {item['discount']}% | Trạng thái: {status}")

    elif choice == '2':
        sp_id = input("\nNhập mã sản phẩm khách muốn mua: ").strip().upper()
        
        found_item = None
        for item in product_list:
            if item["product_id"] == sp_id:
                found_item = item
                break
                
        if not found_item:
            print("Không tìm thấy sản phẩm cần bán")
            continue
            
        try:
            buy_qty = int(input("Nhập số lượng khách mua: "))
            if buy_qty <= 0:
                print("Số lượng mua không hợp lệ")
                continue
        except ValueError:
            print("Số lượng mua không hợp lệ")
            continue
            
        if buy_qty > found_item["quantity"]:
            print("Số lượng trong kho không đủ để bán")
            continue
            
        discounted_price = found_item["price"] * (100 - found_item["discount"]) / 100
        total_payment = int(discounted_price * buy_qty)
        
        found_item["quantity"] -= buy_qty
        found_item["sold"] += buy_qty
        
        print(f"=> Bán thành công! Tổng tiền khách cần thanh toán: {total_payment:,} VND")

    elif choice == '3':
        sp_id = input("\nNhập mã sản phẩm khách muốn đổi/trả: ").strip().upper()
        
        found_item = None
        for item in product_list:
            if item["product_id"] == sp_id:
                found_item = item
                break
                
        if not found_item:
            print("Không tìm thấy sản phẩm cần đổi trả")
            continue
            
        try:
            return_qty = int(input("Nhập số lượng đổi/trả: "))
            if return_qty <= 0:
                print("Số lượng đổi/trả không hợp lệ")
                continue
        except ValueError:
            print("Số lượng đổi/trả không hợp lệ")
            continue
            
        if return_qty > found_item["sold"]:
            print("Số lượng đổi/trả không được vượt quá số lượng đã bán")
            continue
            
        discounted_price = found_item["price"] * (100 - found_item["discount"]) / 100
        refund_amount = int(discounted_price * return_qty)
        
        found_item["sold"] -= return_qty
        found_item["quantity"] += return_qty
        found_item["returned"] += return_qty
        
        print(f"=> Xử lý đổi/trả thành công! Số tiền hoàn lại cho khách: {refund_amount:,} VND")

    elif choice == '4':
        sp_id = input("\nNhập mã sản phẩm cần áp dụng giảm giá: ").strip().upper()
        
        found_item = None
        for item in product_list:
            if item["product_id"] == sp_id:
                found_item = item
                break
                
        if not found_item:
            print("Không tìm thấy sản phẩm")
            continue
            
        try:
            new_discount = int(input("Nhập phần trăm giảm giá (0-70): "))
            if new_discount < 0 or new_discount > 70:
                print("Phần trăm giảm giá không hợp lệ")
                continue
        except ValueError:
            print("Phần trăm giảm giá không hợp lệ")
            continue
            
        found_item["discount"] = new_discount
        print(f"=> Cập nhật thành công! Sản phẩm '{sp_id}' đang được giảm giá {new_discount}%.")

    elif choice == '5':
        sp_id = input("\nNhập mã sản phẩm cần nhập thêm: ").strip().upper()
        
        found_item = None
        for item in product_list:
            if item["product_id"] == sp_id:
                found_item = item
                break
                
        if not found_item:
            print("Không tìm thấy sản phẩm cần nhập kho")
            continue
            
        try:
            import_qty = int(input("Nhập số lượng nhập thêm: "))
            if import_qty <= 0:
                print("Số lượng nhập kho không hợp lệ")
                continue
        except ValueError:
            print("Số lượng nhập kho không hợp lệ")
            continue
            
        found_item["quantity"] += import_qty
        print(f"=> Nhập kho thành công! Tồn kho hiện tại của '{sp_id}' là {found_item['quantity']}.")

    elif choice == '6':
        print("\nThoát chương trình. Sau đó dừng chương trình.")
        break