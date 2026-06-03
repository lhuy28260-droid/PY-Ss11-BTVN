product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7
    }
]

while True:
    print("\n===== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY =====")
    print("1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho")
    print("2. Bán sản phẩm cho khách hàng")
    print("3. Nhập thêm hàng vào kho")
    print("4. Xem báo cáo doanh thu")
    print("5. Thoát chương trình")
    print("===========================================")
    
    choice = input("Mời bạn chọn chức năng (1-5): ").strip()

    if choice not in ['1', '2', '3', '4', '5']:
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
                
                print(f"{index + 1}. Mã SP: {item['product_id']} | Tên: {item['product_name']} | Giá: {item['price']} | Tồn kho: {item['quantity']} | Đã bán: {item['sold']} | Trạng thái: {status}")

    elif choice == '2':
        sp_id = input("\nNhập mã sản phẩm khách muốn mua: ").strip().upper()
        
        found_item = None
        for item in product_list:
            if item["product_id"] == sp_id:
                found_item = item
                break
                
        if not found_item:
            print("Không tìm thấy sản phẩm cần bán/Nhập kho")
            continue
            
        try:
            buy_qty = int(input("Nhập số lượng khách mua: "))
            if buy_qty <= 0:
                print("Số lượng mua/Nhập kho không hợp lệ")
                continue
        except ValueError:
            print("Số lượng mua/Nhập kho không hợp lệ")
            continue
            
        if buy_qty > found_item["quantity"]:
            print("Số lượng trong kho không đủ để bán")
            continue
            
        found_item["quantity"] -= buy_qty
        found_item["sold"] += buy_qty
        thanh_tien = buy_qty * found_item["price"]
        
        print(f"=> Bán thành công! Khách hàng cần thanh toán: {thanh_tien} VND")

    elif choice == '3':
        sp_id = input("\nNhập mã sản phẩm cần nhập thêm: ").strip().upper()
        
        found_item = None
        for item in product_list:
            if item["product_id"] == sp_id:
                found_item = item
                break
                
        if not found_item:
            print("Không tìm thấy sản phẩm cần bán/Nhập kho")
            continue
            
        try:
            import_qty = int(input("Nhập số lượng nhập thêm: "))
            if import_qty <= 0:
                print("Số lượng mua/Nhập kho không hợp lệ")
                continue
        except ValueError:
            print("Số lượng mua/Nhập kho không hợp lệ")
            continue
            
        found_item["quantity"] += import_qty
        print(f"=> Nhập kho thành công! Tồn kho hiện tại của '{sp_id}' là {found_item['quantity']}.")

    elif choice == '4':
        total_sold_all = sum(item["sold"] for item in product_list)
        
        if total_sold_all == 0:
            print("\nChưa có doanh thu phát sinh.")
        else:
            print("\n===== BÁO CÁO DOANH THU CỬA HÀNG YODY =====")
            total_revenue = 0
            best_seller_name = ""
            max_sold = -1
            
            for index, item in enumerate(product_list):
                revenue = item["price"] * item["sold"]
                total_revenue += revenue
                
                if item["sold"] > max_sold:
                    max_sold = item["sold"]
                    best_seller_name = item["product_name"]
                
                print(f"{index + 1}. {item['product_name']} | Đã bán: {item['sold']} | Doanh thu: {revenue}")
                
            print("-" * 43)
            print(f"Tổng doanh thu: {total_revenue}")
            print(f"Sản phẩm bán chạy nhất: {best_seller_name}")

    elif choice == '5':
        print("\nThoát chương trình.")
        break