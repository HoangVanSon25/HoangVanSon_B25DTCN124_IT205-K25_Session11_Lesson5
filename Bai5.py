# 1. Phân tích Input / Output
# Dữ liệu đầu vào (Input):
# Lựa chọn menu từ người dùng: Chuỗi kí tự (String) sau đó chuyển đổi/kiểm tra.
# Mã sản phẩm: Chuỗi kí tự (String), cần xử lý khoảng trắng thừa (.strip()) và viết hoa (.upper()).
# Số lượng mua / Số lượng đổi trả / Số lượng nhập kho: Số nguyên (Integer).
# Phần trăm giảm giá: Số nguyên (Integer).
# Dữ liệu đầu ra (Output):
# Menu hiển thị trực quan dạng văn bản.
# Danh sách sản phẩm được định dạng rõ ràng kèm trạng thái kho (Còn hàng, Sắp hết hàng, Hết hàng).
# Các thông báo lỗi (Edge cases) hoặc thông báo thành công kèm số tiền cụ thể (Tổng tiền thanh toán, số tiền hoàn trả).
# 2. Đề xuất giải pháp & Xử lý bẫy dữ liệu (Edge Cases)
# Cấu trúc dữ liệu: Sử dụng một danh sách product_list chứa các dictionary để dễ dàng truy xuất và cập nhật theo key.
# Chuẩn hóa dữ liệu: Sử dụng phương thức .strip().upper() cho mọi đầu vào là mã sản phẩm để tránh lỗi nhập lệch chữ hoa/thường hoặc khoảng trắng.
# Kiểm tra tính hợp lệ (Validation):
# Sử dụng .isdigit() để kiểm tra xem dữ liệu số nhập vào có phải số nguyên dương hay không trước khi ép kiểu int(), tránh crash chương trình khi người dùng nhập chữ.

# Tạo vòng lặp while True để duy trì menu cho đến khi người dùng chọn chức năng thoát (Chức năng 6).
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
    
    choice = input("Nhập lựa chọn của bạn (1-6): ").strip()
    
    # CHỨC NĂNG 1: Hiển thị danh sách sản phẩm
    if choice == "1":
        if not product_list:
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            print("\nDanh sách sản phẩm hiện tại:")
            for index, prod in enumerate(product_list, start=1):
                if prod["quantity"] == 0:
                    status = "Hết hàng"
                elif prod["quantity"] <= 5:
                    status = "Sắp hết hàng"
                else:
                    status = "Còn hàng"
                
                print(f"{index}. Mã SP: {prod['product_id']} | Tên: {prod['product_name']} | "
                      f"Giá: {prod['price']} | Tồn kho: {prod['quantity']} | Đã bán: {prod['sold']} | "
                      f"Đổi trả: {prod['returned']} | Giảm giá: {prod['discount']}% | Trạng thái: {status}")

    # CHỨC NĂNG 2: Bán sản phẩm cho khách hàng
    elif choice == "2":
        search_id = input("Nhập mã sản phẩm khách muốn mua: ").strip().upper()
        product = None
        for prod in product_list:
            if prod["product_id"] == search_id:
                product = prod
                break
        
        if product is None:
            print("Không tìm thấy sản phẩm cần bán.")
            continue
            
        quantity_input = input("Nhập số lượng khách mua: ").strip()
        if not quantity_input.isdigit() or int(quantity_input) <= 0:
            print("Số lượng mua không hợp lệ (phải là số nguyên dương).")
            continue
            
        buy_quantity = int(quantity_input)
        
        if buy_quantity > product["quantity"]:
            print("Số lượng trong kho không đủ để bán.")
            continue
            
        discounted_price = product["price"] * (100 - product["discount"]) / 100
        total_price = discounted_price * buy_quantity
        
        product["quantity"] -= buy_quantity
        product["sold"] += buy_quantity
        
        print(f"Bán hàng thành công! Tổng tiền khách cần thanh toán: {int(total_price):,} VNĐ")

    # CHỨC NĂNG 3: Xử lý đổi trả sản phẩm
    elif choice == "3":
        search_id = input("Nhập mã sản phẩm khách muốn đổi/trả: ").strip().upper()
        
        product = None
        for prod in product_list:
            if prod["product_id"] == search_id:
                product = prod
                break
                
        if product is None:
            print("Không tìm thấy sản phẩm cần đổi trả.")
            continue
            
        return_input = input("Nhập số lượng đổi/trả: ").strip()
        if not return_input.isdigit() or int(return_input) <= 0:
            print("Số lượng đổi/trả không hợp lệ.")
            continue
            
        return_quantity = int(return_input)
        if return_quantity > product["sold"]:
            print("Số lượng đổi/trả không được vượt quá số lượng đã bán.")
            continue
        product["sold"] -= return_quantity
        product["quantity"] += return_quantity
        product["returned"] += return_quantity
    
        discounted_price = product["price"] * (100 - product["discount"]) / 100
        refund_money = discounted_price * return_quantity
        
        print(f"Xử lý đổi trả thành công! Số tiền hoàn lại cho khách: {int(refund_money):,} VNĐ")

    # CHỨC NĂNG 4: Áp dụng giảm giá cho sản phẩm
    elif choice == "4":
        search_id = input("Nhập mã sản phẩm cần áp dụng giảm giá: ").strip().upper()
        
        product = None
        for prod in product_list:
            if prod["product_id"] == search_id:
                product = prod
                break
                
        if product is None:
            print("Không tìm thấy sản phẩm cần áp dụng giảm giá.")
            continue
            
        discount_input = input("Nhập phần trăm giảm giá (0 - 70): ").strip()
    
        if not discount_input.isdigit():
            print("Phần trăm giảm giá không hợp lệ.")
            continue
            
        discount_value = int(discount_input)
        if discount_value < 0 or discount_value > 70:
            print("Phần trăm giảm giá không hợp lệ. Chỉ cho phép từ 0% đến 70%.")
            continue
            
        product["discount"] = discount_value
        print(f"Cập nhật giảm giá thành công cho sản phẩm {product['product_id']}: {discount_value}%")

    # CHỨC NĂNG 5: Nhập thêm hàng vào kho cửa hàng
    elif choice == "5":
        search_id = input("Nhập mã sản phẩm cần nhập thêm: ").strip().upper()
        
        product = None
        for prod in product_list:
            if prod["product_id"] == search_id:
                product = prod
                break
                
        if product is None:
            print("Không tìm thấy sản phẩm trong kho hệ thống.")
            continue
            
        import_input = input("Nhập số lượng nhập thêm: ").strip()
        if not import_input.isdigit() or int(import_input) <= 0:
            print("Số lượng nhập thêm phải là số nguyên dương.")
            continue
            
        import_quantity = int(import_input)
        
        product["quantity"] += import_quantity
        print(f"Nhập hàng thành công! Số lượng tồn kho mới của {product['product_id']} là: {product['quantity']}")

    # CHỨC NĂNG 6: Thoát chương trình
    elif choice == "6":
        print("Thoát chương trình.")
        break

    else:
        print('"Lựa chọn không hợp lệ", vui lòng nhập lại!')