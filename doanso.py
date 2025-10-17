import random

def run():
    so = random.randint(1,100)
    i = 0
    while (i <7):
        so_ban = int(input("Nhập số của bạn: "))
        if(so == so_ban):
            print('Bạn đã đoán chính xác số: ',so)
            break
        if(so > so_ban):
            print('Bạn chọn số thấp hơn.')
            i = i + 1
            continue
        else:
            print('Bạn chọn số cao hơn.')
            i = i + 1
            continue
    print('Bạn hết lượt chọn.')

run()