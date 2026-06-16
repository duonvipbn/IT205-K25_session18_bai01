products = [
    {'id': 'P01', 'name': 'Coca Cola', 'price': 15000},
    {'id': 'P02', 'name': 'Banh mi', 'price': 20000}
]

def display_menu():
    print("\n" + "="*40)
    print(f"{'QUAN LY CUA HANG - MINI STORE':^40}")
    print("="*40)
    print("1. Xem danh sach san pham hien co")
    print("2. Them moi mot san pham")
    print("3. Cap nhat gia san pham theo Id")
    print("4. Thoat chuong trinh")
    print("="*40)

def show_products(products_list):
    if not products_list:
        print("Cua hang hien chua co san pham nao!")
        return

    print("\n--- DANH SACH SAN PHAM ---")
    print(f"{'ID':<10} | {'Ten san pham':<20} | {'Gia ban':<15}")
    print("-"*50)
    for prod in products_list:
        print(f"{prod['id']:<10} | {prod['name']:<20} | {prod['price']:<15,}")
    print("-"*50)

def add_product(products_list):
    print("\n--- THEM SAN PHAM MOI ---")
    
    while True:
        p_id = input("Nhap ID san pham: ").strip().upper()
        if p_id == "":
            print("ID khong duoc de rong! Vui long nhap lai.")
            continue
        
        id_exists = False
        for prod in products_list:
            if prod['id'] == p_id:
                id_exists = True
                break
        if id_exists:
            print("ID nay da ton tai! Vui long nhap ID khac.")
            continue
        break

    while True:
        p_name = input("Nhap ten san pham: ").strip()
        if p_name == "":
            print("Ten san pham khong duoc de rong! Vui long nhap lai.")
            continue
        break

    while True:
        try:
            raw_price = input("Nhap gia ban: ").strip()
            if raw_price == "":
                print("Gia san pham khong duoc de rong!")
                continue
            
            p_price = int(raw_price)
            if p_price <= 0:
                print("Gia ban phai la so nguyen lon hon 0!")
                continue
            break
        except ValueError:
            print("Gia ban phai la so nguyen hop le!")

    products_list.append({
        'id': p_id,
        'name': p_name,
        'price': p_price
    })
    print("Them san pham thanh cong!")

def update_price(products_list):
    print("\n--- CAP NHAT GIA SAN PHAM ---")
    p_id_input = input("Nhap ma san pham can sua gia: ").strip().upper()
    
    found_product = None
    for prod in products_list:
        if prod['id'] == p_id_input:
            found_product = prod
            break

    if found_product:
        print(f"Tim thay san pham: {found_product['name']} (Gia hien tai: {found_product['price']:,})")
        
        while True:
            try:
                raw_price = input("Nhap gia moi cua san pham: ").strip()
                if raw_price == "":
                    print("Gia san pham khong duoc de rong!")
                    continue
                
                p_new_price = int(raw_price)
                if p_new_price <= 0:
                    print("Gia ban phai la so nguyen lon hon 0!")
                    continue
                break
            except ValueError:
                print("Gia ban phai la so nguyen hop le!")
                
        found_product['price'] = p_new_price
        print("Cap nhat gia thanh cong!")
    else:
        print(f"Khong tim thay san pham co ma [{p_id_input}]!")

def main():
    while True:
        display_menu()
        p_choice = input("Nhap lua chon (1-4): ").strip()
        
        match p_choice:
            case '1':
                show_products(products)
            case '2':
                add_product(products)
            case '3':
                update_price(products)
            case '4':
                print("\nCam on ban da su dung phan mem!")
                print("[Chuong trinh ket thuc!]")
                break
            case _:
                print("Lua chon khong hop le! Vui long nhap tu 1 den 4.")

if __name__ == "__main__":
    main()