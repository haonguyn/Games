import tkinter as tk
from tkinter import messagebox
import requests
import datetime

def shorten_url():
    long_url = entry_long.get().strip()
    if not long_url:
        messagebox.showwarning("Lỗi", "Hãy nhập URL trước.")
        return

    try:
        api_url = f"https://tinyurl.com/api-create.php?url={long_url}"
        response = requests.get(api_url)
        if response.status_code == 200:
            short_url = response.text
            entry_short.delete(0, tk.END)
            entry_short.insert(0, short_url)

            save_history(long_url, short_url)
        else:
            messagebox.showerror("Lỗi", "Không thể rút gọn URL.")
    except Exception as e:
        messagebox.showerror("Lỗi", f"Đã xảy ra lỗi: {e}")

def save_history(long_url, short_url):
    now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open("tool/url_history.txt", "a", encoding='utf-8') as f:
        f.write(f"[{now}]\nLong : {long_url}\nShort: {short_url}\n\n")

def copy_to_clipboard():
    short_url = entry_short.get()
    if short_url:
        root.clipboard_clear()
        root.clipboard_append(short_url)
        messagebox.showinfo("Đã copy", "Link đã được copy vào clipboard.")

# UI
root = tk.Tk()
root.title("🌐 URL Shortener Mini")
root.geometry("400x250")
root.resizable(False, False)

tk.Label(root, text="🔗 Nhập URL dài:", font=('Arial', 12)).pack(pady=5)
entry_long = tk.Entry(root, font=('Arial', 11), width=45)
entry_long.pack(pady=5)

btn_shorten = tk.Button(root, text="✂️ Rút Gọn", font=('Arial', 12), command=shorten_url)
btn_shorten.pack(pady=10)

tk.Label(root, text="➡️ URL Rút Gọn:", font=('Arial', 12)).pack(pady=5)
entry_short = tk.Entry(root, font=('Arial', 11), width=45)
entry_short.pack(pady=5)

btn_copy = tk.Button(root, text="📋 Copy URL", font=('Arial', 11), command=copy_to_clipboard)
btn_copy.pack(pady=10)

root.mainloop()
