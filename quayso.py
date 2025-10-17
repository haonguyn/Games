import tkinter as tk
import random

def quay_so():
    a = random.randint(1, 6)
    b = random.randint(1, 6)
    c = random.randint(1, 6)

    ket_qua_var.set(f'{a}   {b}   {c}')
    if a == b == c:
        thong_bao_var.set('🎉 Nổ Hũ 🎉')
    elif a == b or b == c or a == c:
        thong_bao_var.set('🥈 Giải 2 🥈')
    else:
        thong_bao_var.set('💨 Trật Lất 💨')

# Tạo cửa sổ
root = tk.Tk()
root.title("Máy Quay Số May Mắn")
root.geometry("300x200")
root.resizable(False, False)

# Biến lưu kết quả và thông báo
ket_qua_var = tk.StringVar()
thong_bao_var = tk.StringVar()

# Tiêu đề
label_title = tk.Label(root, text="Kết Quả Số Quay", font=('Arial', 14, 'bold'))
label_title.pack(pady=10)

# Kết quả số
label_ket_qua = tk.Label(root, textvariable=ket_qua_var, font=('Arial', 18))
label_ket_qua.pack()

# Thông báo
label_thong_bao = tk.Label(root, textvariable=thong_bao_var, font=('Arial', 12), fg='blue')
label_thong_bao.pack(pady=5)

# Nút quay
btn_quay = tk.Button(root, text="Quay", command=quay_so, font=('Arial', 12), width=10)
btn_quay.pack(pady=10)

# Chạy app
root.mainloop()
