cart_items = [
         {
         	"id": "P001", 
         	"name": "Dien thoai iPhone 15",
         	"number": 1,
         	"price": 25000000
         },
         {
         	"id": "P002",
         	"name": "Op lung Silicon", 
         	"number": 2, 
         	"price": 150000
         }
]

while True:
    print("\n=================================")
    print("SHOPEE CART MANAGEMENT SYSTEM")
    print("=================================")
    print("1. Xem chi tiet gio hang & Tinh tong tien")
    print("2. Them san pham moi / Cong don so luong")
    print("3. Cap nhat so luong cua mot san pham")
    print("4. Xoa san pham khoi gio hang")
    print("5. Thoat chuong trinh")
    print("==================================")

    choice = input("Moi ban chon chuc nang (1-5): ")

    match choice:
        case "1":
            print("---- Chi tiet gio hang ---")
            print(f"{'STT':<3} | {'Ma san pham':<5} | {'Ten san pham':<20} {'SL':<5} | {'Don gia':<10} | {'Thanh tien':<15}")
            total_product = 0
            total = 0
            for index ,value in enumerate (cart_items, start= 1):
                print(f"{index:<3} | {value.get('id'):<5} | {value.get('name'):<20} {value.get('number'):<5} | {value.get('price'):<10} | {value.get('number') * value.get('price'):<15}")
                total_product += value.get('number')
                total += value.get('number') * value.get('price')
            print("Tong so luong san pham trong gio: ", total_product)
            print("Tong tien thanh toan: ", total)

        case "2":
            pro_id = input("Nhap ma san pham: ")
            pro_name = input("Nhap vao ten san pham: ")
            while True:
                pro_number = input("Nhap vao so luong: ")
                if (pro_number.isdigit()):
                    pro_number= int(pro_number)
                    break
                else:
                    print("Ban nhap ko phai số !!!")
            while True:
                pro_price = input("Nhap vao don gia: ")
                if (pro_price.isdigit()):
                    pro_price = int(pro_price)
                    break
                else:
                    print("Ban nhap ko phai số !!!")
                # kiem tra co ton tai hay ko => dung for
            found = False    
            for index, value in enumerate (cart_items):
                if (pro_id == value.get("id")):
                    print("ID CO TON TAI, TIEN HANH CAP NHAT")
                    cart_items[index]["number"] += pro_number
                    cart_items[index]["name"] = pro_name       
                    cart_items[index]["price"] = pro_price     
                    found = True
                    break
            if(not found):
                    print("ID KHONG TON TAI, TIEN HANH THEM MOI")
                    new_product = {
                        "id": pro_id,
                        "name": pro_name,
                        "number": pro_number,
                        "price": pro_price
                    }
        case "3":
            update_pro_id = input("Nhap vao id can cap nhat")
            while True:
                update_pro_number = input("Nhap vao so luong can cap nhat")
                if (update_pro_number.isdigit()):
                    update_pro_number = int (update_pro_number)
                    break
                else:
                    print("Ban nhap ko hop le")
            found = False
            for index, value in enumerate(cart_items):
                if (update_pro_id == value.get("id")):
                    print("Co ton tai, tien hanh cap nhat!")
                    cart_items[index]["number"] = update_pro_number
                    found = True
                    break
                if (not found):
                    print("Khong ton tai")
        case "4":
            del_pro_id = input("Nhập vào id cần xóa: ") 
            found = False; 
            for index, value in enumerate(cart_items):
                if (del_pro_id == value.get("id")):
                    print("Có tồn tại, tiến hành xóa!")
                    del cart_items[index]
                    found = True
                    break  
            if (not found):        
                print("Không có tồn tại")
            print()
        case "5":
            print("Thoat chuong trinh")
            break
        case _:
            print("Lua chon ko hop le")            