import random

def run():
    while True:
        print('Bạn chọn (keo / bua / bao):')
        ban = input().strip().lower()  # loại bỏ khoảng trắng, chuyển về chữ thường
        if ban not in ['keo', 'bua', 'bao']:
            print('Lựa chọn không hợp lệ!')
            continue

        may = random.choice(['keo', 'bua', 'bao'])  # chọn ngẫu nhiên từ danh sách
        print('Máy chọn:', may)

        if may == ban:
            print('Hoà')
            break
        elif (may == 'keo' and ban == 'bua') or \
            (may == 'bua' and ban == 'bao') or \
            (may == 'bao' and ban == 'keo'):
            print('Bạn Thắng')
            break
        else:
            print('Bạn Thua')
            break

run()
