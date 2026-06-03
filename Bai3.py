product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 15
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 10
    }
]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Thêm sản phẩm mới")
    print("3. Cập nhật thông tin sản phẩm")
    print("4. Xóa sản phẩm theo mã")
    print("5. Thoát chương trình")
    
    choice = input("Nhập lựa chọn của bạn (1-5): ").strip()
    
    if choice not in ['1', '2', '3', '4', '5']:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    if choice == '5':
        print("Thoát chương trình.")
        break
        
    elif choice == '1':
        if len(product_list) == 0:
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            print("Danh sách sản phẩm hiện tại:")
            for p in product_list:
                print(f"Mã SP: {p['product_id']} | Tên: {p['product_name']} | Giá: {p['price']} | Số lượng: {p['quantity']}")
                
    elif choice == '2':
        p_id = input("Nhập mã sản phẩm: ").strip().upper()
        
        is_duplicate = False
        for p in product_list:
            if p['product_id'] == p_id:
                is_duplicate = True
                break
                
        if is_duplicate:
            print("Mã sản phẩm bị trùng")
            continue
            
        p_name = input("Nhập tên sản phẩm: ").strip().title()
        price_str = input("Nhập giá sản phẩm: ").strip()
        qty_str = input("Nhập số lượng sản phẩm: ").strip()
        
        if not price_str.isdigit() or int(price_str) <= 0 or not qty_str.isdigit() or int(qty_str) <= 0:
            print("Giá/Số lượng không hợp lệ")
            continue
            
        product_list.append({
            "product_id": p_id,
            "product_name": p_name,
            "price": int(price_str),
            "quantity": int(qty_str)
        })
        print("Thêm sản phẩm thành công")
        
    elif choice == '3':
        p_id = input("Nhập mã sản phẩm cần cập nhật: ").strip().upper()
        
        target_index = -1
        for i in range(len(product_list)):
            if product_list[i]['product_id'] == p_id:
                target_index = i
                break
                
        if target_index == -1:
            print("Không tìm thấy mã sản phẩm cần cập nhật!")
            continue
            
        p_name = input("Nhập tên sản phẩm: ").strip().title()
        price_str = input("Nhập giá sản phẩm: ").strip()
        qty_str = input("Nhập số lượng tồn kho: ").strip()
        
        if not price_str.isdigit() or int(price_str) <= 0 or not qty_str.isdigit() or int(qty_str) <= 0:
            print("Giá/Số lượng không hợp lệ")
            continue
            
        product_list[target_index]['product_name'] = p_name
        product_list[target_index]['price'] = int(price_str)
        product_list[target_index]['quantity'] = int(qty_str)
        print("Cập nhật thành công!")
        
    elif choice == '4':
        p_id = input("Nhập mã sản phẩm cần xóa: ").strip().upper()
        
        target_index = -1
        for i in range(len(product_list)):
            if product_list[i]['product_id'] == p_id:
                target_index = i
                break
                
        if target_index == -1:
            print("Không tìm thấy mã sản phẩm cần xoá!")
            continue
            
        del product_list[target_index]
        print("Xóa thành công!")