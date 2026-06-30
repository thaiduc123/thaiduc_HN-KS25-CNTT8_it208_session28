class Product():
    def __init__(self, id, name, price, quantity_sold, discount):
        self.id = id
        self.name = name
        self.price = price
        self.quantity_sold = quantity_sold
        self.discount = discount
        self.total_revenue = 0
        self.revenue_type = None
        
    def calculate_revenue(self):
        revenue = self.price * self.quantity_sold - self.discount
        if revenue < 0:
            revenue = 0
        self.total_revenue = revenue
        
    def classify_revenue(self):
        if self.total_revenue < 5000000:
            self.revenue_type = "Thấp"
        elif 5000000 <= self.total_revenue < 20000000:
            self.revenue_type = "Trung bình"
        elif 20000000 <= self.total_revenue < 50000000:
            self.revenue_type = "Khá"
        else:
            self.revenue_type = "Cao"
    
class ProductManager():
    def __init__(self):
        self.products = []
        
    def show_all(self):
        if len (self.products) == 0:
            print("Chua co san pham nao")
        else:
            for value in self.products:
                print(f"ID: {value.id} | Tên: {value.name} | Giá bán: {value.price} | Số lượng đã bán: {value.quantity_sold} | Giảm giá: {value.discount} | Tổng doanh thu: {value.total_revenue} | Phân loại doanh thu: {value.revenue_type}")
    
    def add_product(self):
        id = input("Nhap vao ID san pham: ").strip().upper()
        if id == "":
            print("ID khong duoc de trong")
            return
        
        for value in self.products:
            if value.id == id:
                print("San pham da ton tai")
                return
        
        name = input("Nhap vao ten san pham: ").strip()
        if name == "":
            print("Ten san pham khong duoc de trong")
            return
        
        price = input("Nhap gia ban: ").strip()
        if price=="":
            print("Gia ban khong duoc de trong")
            return
        elif not price.isnumeric():
            print("Gia nhap vao phai la so")
            return
        elif float(price) <= 0:
            print("Gia nhap vao phai >0")
            return
        else:
            price = float(price)
            
        quantity_sold = input("Nhap so luong da ban: ").strip()
        if quantity_sold=="":
            print("So luong ban khong duoc de trong")
            return
        elif not quantity_sold.isnumeric():
            print("so luong nhap vao phai la so")
            return
        elif float(quantity_sold) <= 0:
            print("so luong nhap vao phai >0")
            return
        else:
            quantity_sold = float(quantity_sold)
            
        discount = input("Nhap muc giam gia: ").strip()
        if discount=="":
            print("muc giam gia khong duoc de trong")
            return
        elif not discount.isnumeric():
            print("muc giam gia phai la so")
            return
        elif float(discount) < 0:
            print("so luong nhap vao phai >= 0")
            return
        else:
            discount = float(discount)
            
        new_product = Product(id, name, price, quantity_sold, discount)
        new_product.calculate_revenue()
        new_product.classify_revenue()
        self.products.append(new_product)
        print("Them san pham thanh cong")
    def update_product(self):
        id = input("Nhap vao ID san pham: ").strip().upper()
        if id == "":
            print("ID khong duoc de trong")
            return
        found = False
        for value in self.products:
            if value.id == id:
                found = True
                price = input("Nhap gia ban moi: ").strip()
                if price=="":
                    print("Gia ban khong duoc de trong")
                    return
                elif not price.isnumeric():
                    print("Gia nhap vao phai la so")
                    return
                elif float(price) <= 0:
                    print("Gia nhap vao phai >0")
                    return
                else:
                    price = float(price)            
                        
                quantity_sold = input("Nhap so luong da ban moi: ").strip()
                if quantity_sold=="":
                    print("So luong ban khong duoc de trong")
                    return
                elif not quantity_sold.isnumeric():
                    print("so luong nhap vao phai la so")
                    return
                elif float(quantity_sold) <= 0:
                    print("so luong nhap vao phai >0")
                    return
                else:
                    quantity_sold = float(quantity_sold)      
                              
                discount = input("Nhap muc giam gia moi: ").strip()
                if discount=="":
                    print("muc giam gia khong duoc de trong")
                    return
                elif not discount.isnumeric():
                    print("muc giam gia phai la so")
                    return
                elif float(discount) < 0:
                    print("so luong nhap vao phai >= 0")
                    return
                else:
                    discount = float(discount)
                    
                value.price = price
                value.quantity_sold = quantity_sold
                value.discount = discount
                value.calculate_revenue()
                value.classify_revenue()
                print("Cập nhật sản phẩm thành công")
        if found == False:
            print("Khong tim thay san pham")
    def delete_product(self):
        id = input("Nhap vao ID san pham can xoa: ").strip().upper()
        if id == "":
            print("ID khong duoc de trong")
            return
        found = False
        for value in self.products:
            if value.id == id:
                found = True
                confirm = input("Ban co chac muon xoa san pham nay khong? (Y/N): ").strip().upper()
                if confirm == "Y":
                    self.products.remove(value)
                    print("Xoa san pham thanh cong")
                    return
                elif confirm == "N":
                    print("Da huy thao tac xoa!")
                    return
                else:
                    print("Lua chon khong hop le")
                    return
        if found == False:
            print("Khong tim thay san pham can xoa")
    def search_product(self):
        id = input("Nhap vao ID san pham can tim: ").strip().upper()
        if id == "":
            print("ID khong duoc de trong")
            return
        for value in self.products:
            if value.id == id:
                print(f"ID: {value.id} | Tên: {value.name} | Giá bán: {value.price} | Số lượng đã bán: {value.quantity_sold} | Giảm giá: {value.discount} | Tổng doanh thu: {value.total_revenue} | Phân loại doanh thu: {value.revenue_type}")
                return
        print("Khong tim thay san pham")
        
manager = ProductManager()
while True:
    print(
        """
================ MENU ================
1. Hiển thị danh sách sản phẩm
2. Thêm sản phẩm mới
3. Cập nhật sản phẩm
4. Xóa sản phẩm
5. Tìm kiếm sản phẩm
6. Thoát
=====================================
        """
    )
    choice = input("Nhap lua chon cua ban: ").strip()
    match choice:
        case "1":
            manager.show_all()
        case "2":
            manager.add_product()
        case "3":
            manager.update_product()
        case "4":
            manager.delete_product()
        case "5":
            manager.search_product()
        case "6":
            print("Da thoat")
            break
        case _:
            print("Lua chon khong hop le")