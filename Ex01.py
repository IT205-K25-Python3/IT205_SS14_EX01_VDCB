'''
PHAN TICH LOI:

1. Thu tu truyen tham so sai:
   - Khi goi ham: calculate_final_price(100000, 15000, 0.1)
   - Gia tri 15000 (phi ship) da bi gan vao tham so discount (ty le giam gia).
   - Gia tri 0.1 (ty le giam gia) da bi gan vao tham so shipping_fee (phi ship).
   - Tham so price nhan dung 100000.

2. Ly do ket qua la so am khoi lon:
   - Cong thuc tinh: total = price - (price * discount) + shipping_fee
   - Voi gia tri gan sai, phep tinh tro thanh:
     total = 100000 - (100000 * 15000) + 0.1
   - 100000 * 15000 = 1.500.000.000
   - 100000 - 1.500.000.000 = -1.499.999.900
   - Cong them 0.1 ket qua la -1499999999.9.
   - Ly do: May tinh xem 15000 la ty le giam gia (1500000%), nen giam luong lon hon gia goc.

3. Ly do loi TypeError:
   - Dong: final_payment = order_total + 5000 gay loi.
   - order_total co gia tri la None.
   - Ham khong co lenh return nen tra ve None mac dinh.
   - Khong the cong None voi so nguyen 5000.

4. Gia tri cua order_total:
   - order_total = None.
   - Ly do: Ham chi dung print() de hien thi, khong dung return de tra ve ket qua.

5. Khac biet print() va return:
   - print(): Chi hien thi ra man hinh cho nguoi dung xem, khong tra ve gia tri de tinh toan.
   - return: Tra ve gia tri cho ham goi, cho phep lu tru vao bien va tiep tuc tinh toan.

6. Cach sua loi:
   - Thay print(total) bang return total trong ham.
   - Dieu chinh thu tu truyen argument khi goi ham: (price, discount, shipping_fee).
'''

def calculate_final_price(price, discount, shipping_fee):
    '''
    Tinh tong tien sau giam gia va cong phi ship.
    Tra ve gia tri tong tien.
    '''
    total = price - (price * discount) + shipping_fee
    return total
order_total = calculate_final_price(100000, 0.1, 15000)

final_payment = order_total + 5000

print("Khach hang can thanh toan:", final_payment)