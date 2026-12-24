# 1. Tạo Class Item (Sản phẩm)
class Item:
    def __init__(self, ten_sp, gia_tien):
        self.ten_sp = ten_sp
        self.gia_tien = gia_tien


# 2. Tạo Class Cart (Giỏ hàng)
class Cart:
    def __init__(self, chu_gio_hang):
        self.chu_gio_hang = chu_gio_hang
        self.danh_sach_sp = []  # List chứa các đối tượng Item

    # 3. Phương thức thêm đối tượng Item vào giỏ hàng
    def them_sp(self, item):
        if isinstance(item, Item):
            self.danh_sach_sp.append(item)
            print(f"Đã thêm '{item.ten_sp}' vào giỏ hàng của {self.chu_gio_hang}.")
        else:
            print("Lỗi: Sản phẩm thêm vào phải là một đối tượng thuộc class Item!")

    # 4. Phương thức tính tổng tiền và in hóa đơn
    def tinh_tong_tien(self):
        tong_tien = 0
        
        print("\n" + "=" * 35)
        print(f"HÓA ĐƠN - KHÁCH HÀNG: {self.chu_gio_hang.upper()}")
        print("=" * 35)
        
        if not self.danh_sach_sp:
            print("Giỏ hàng đang trống.")
        else:
            for stt, sp in enumerate(self.danh_sach_sp, start=1):
                print(f"{stt}. {sp.ten_sp:<20} {sp.gia_tien:>10,.0f} VNĐ")
                tong_tien += sp.gia_tien
                
        print("-" * 35)
        print(f"{'TỔNG TIỀN:':<23} {tong_tien:>10,.0f} VNĐ")
        print("=" * 35)


# --- Chạy thử chương trình ---
if __name__ == "__main__":
    # Tạo các đối tượng sản phẩm (Item)
    sp1 = Item("Bàn phím cơ", 1200000)
    sp2 = Item("Chuột không dây", 450000)
    sp3 = Item("Lót chuột", 150000)

    # Tạo đối tượng giỏ hàng (Cart)
    gio_hang = Cart("Nguyễn Văn A")

    # Thêm sản phẩm vào giỏ
    gio_hang.them_sp(sp1)
    gio_hang.them_sp(sp2)
    gio_hang.them_sp(sp3)

    # Tính tổng tiền và in hóa đơn
    gio_hang.tinh_tong_tien()