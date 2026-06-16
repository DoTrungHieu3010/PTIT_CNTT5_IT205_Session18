products = [
    {'id': 'P01', 'name': 'Coca Cola', 'price': 15000},
    {'id': 'P02', 'name': 'Bánh mì', 'price': 20000}
]

def show_products(products_list):
    if len(products_list) == 0:
        print("Cửa hàng hiện chưa có sản phẩm nào")
    else:
        print("----- DANH SÁCH SẢN PHẨM -----")
        print("{:<5} | {:<15} | {:<9}".format("ID", "Tên sản phẩm", "Giá bán"))
        print("-" * 35)
        for i in products_list:
            print("{:<5} | {:<15} | {:<9}".format(i["id"], i["name"], i["price"]))
        print("-" * 35)
    
def add_product(products_list):
    while True:
        id = input("Nhập id mới của sản phẩm: ").strip().upper()
        if id == "":
            print("Id không được để trống")
            continue
        name = input("Nhập tên sản phẩm mới: ").strip()
        if name == "":
            print("Tên không được để trống")
            continue
        price = input("Nhập giá bán của sản phẩm: ").strip()
        if not price.isdigit():
            print("Giá bán không hợp lệ")
            continue
        else:
            price = int(price)
            if price <= 0:
                print("Giá bán không hợp lệ")
        new_product = {
            "id" : id,
            "name" : name,
            "price" : price
        }
        products_list.append(new_product)
        print("Thêm sản phẩm thành công")
        break
        
def update_price(products_list):
    find_id = input("Nhập id của sản phầm cần thay đổi: ").strip().upper()
    check = 0
    for i in products_list:
        if find_id == i["id"]:
            print(f"Tìm thấy sản phẩm {i["name"]} (Giá hiện tại: {i["price"]})")
            while True:
                new_price = input("Nhập giá mới: ").strip()
                if not new_price.isdigit():
                    print("Giá bán không hợp lệ")
                    continue
                else:
                    new_price = int(new_price)
                    if new_price <= 0:
                        print("Giá bán không hợp lệ")
                    break
            i["price"] = new_price
            check = 1
            break
    if check == 1:
        print("Cập nhật giá thành công")
    else:
        print(f"Không tìm thấy sản phẩm có mã [{find_id}]")

while True:
    print("""
=====================================
    QUẢN LÝ CỬA HÀNG - MINI STORE
=====================================
1. Xem danh sách sản phẩm hiện có
2. Thêm mới một sản phẩm
3. Cập nhật giá sản phẩm theo ID
4. Thoát chương trình
=====================================    
          """)    
    choice = input("Nhập lựa chọn của bạn: ")
    if not choice.isdigit():
        print("Lựa chọn không hợp lệ")
        continue
    else:
        choice = int(choice)
        
    match choice:
        case 1:
            show_products(products)
            
        case 2:
            add_product(products)
            
        case 3:
            update_price(products)
            
        case 4:
            print("Thoát chương trình")
            break
        
        case _:
            print("Lựa chọn không hợp lệ")