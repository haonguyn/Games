import random
import tkinter as tk

# Biến lưu lựa chọn của người chơi
player_choice = None
i  = 0
# Hàm quay xúc xắc và kiểm tra kết quả
def main():
    global player_choice,i

    if player_choice is None:
        lbl_result.set('Chưa Chọn gì hết.')
        return

    a = random.randint(1, 6)
    b = random.randint(1, 6)
    c = random.randint(1, 6)
    total = a + b + c

    if total > 10:
        result = 'Tài'
    else:
        result = 'Xỉu'

    if result == player_choice:
        i = i + 1
        i_avr.set(i)
        ket_qua_var.set(f'{a} : {b} : {c} = {total} - {result} ➤ Bạn Đoán Đúng!')
        
    else:
        ket_qua_var.set(f'{a} : {b} : {c} = {total} - {result} ➤ Bạn Đoán Sai!')

# Hàm xử lý khi người chơi chọn Tài hoặc Xỉu
def choose(option):
    global player_choice
    player_choice = option
    lbl_status.config(text=f"Đã chọn: {option}")
    lbl_timer.config(text="Đang đếm ngược: 15 giây")
    countdown(5)

# Hàm đếm ngược 15 giây
def countdown(time_left):
    if time_left > 0:
        lbl_timer.config(text=f"Đang đếm ngược: {time_left} giây")
        root.after(1000, countdown, time_left - 1)
    else:
        lbl_timer.config(text="Đang quay...")
        main()

# Giao diện
root = tk.Tk()
root.title("Game Tài Xỉu")
root.geometry("300x250")
root.resizable(False, False)

ket_qua_var = tk.StringVar()
i_avr = tk.StringVar()

lbl_right = tk.Label(root, textvariable=i_avr, font=('Arial', 10))
lbl_right.pack(pady=10)

lbl_status = tk.Label(root, text="Hãy chọn Tài hoặc Xỉu", font=('Arial', 12))
lbl_status.pack(pady=10)

btn_tai = tk.Button(root, text="Tài", font=('Arial', 12), width=10, command=lambda: choose('Tài'))
btn_tai.pack(pady=5)

btn_xiu = tk.Button(root, text="Xỉu", font=('Arial', 12), width=10, command=lambda: choose('Xỉu'))
btn_xiu.pack(pady=5)

lbl_timer = tk.Label(root, text="", font=('Arial', 10))
lbl_timer.pack(pady=10)

lbl_result = tk.Label(root, textvariable=ket_qua_var, font=('Arial', 10))
lbl_result.pack(pady=10)

root.mainloop()
