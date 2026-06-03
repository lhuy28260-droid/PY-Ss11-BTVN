product_info = ("SP001", "Áo polo nam", "Size L", 299000)

product_code = product_info[0]


product_name = product_info[1]


product_length = len(product_info)


temp_list = list(product_info)  
temp_list[3] = 279000           
product_info = tuple(temp_list) 

print(f"Mã sản phẩm: {product_code}")
print(f"Tên sản phẩm: {product_name}")
print(f"Số lượng thông tin sản phẩm: {product_length}")
print(f"Thông tin sản phẩm sau cập nhật: {product_info}")