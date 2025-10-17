import tkinter as tk
from tkinter import messagebox
from PIL import ImageGrab, ImageTk,ImageEnhance,ImageOps
from pyzbar.pyzbar import decode

def handle_paste(event=None):
    try:
        img = ImageGrab.grabclipboard()
        if img is None:
            result_var.set("❌ Clipboard không chứa ảnh.")
            btn_copy.config(state='disabled')
            return

        # Hiển thị preview ảnh
        img_resized = img.resize((200, 100))
        tk_img = ImageTk.PhotoImage(img_resized)
        img_label.config(image=tk_img)
        img_label.image = tk_img

        # Resize và tăng tương phản ảnh để dễ đọc barcode hơn
        img_proc = img.resize((img.width * 2, img.height * 2))
        img_proc = img_proc.convert('L')  # chuyển sang grayscale
        img_proc = ImageEnhance.Contrast(img_proc).enhance(5.5)  # Tăng tương phản
        img_proc = ImageOps.autocontrast(img_proc)

        # Decode barcode
        decoded = decode(img)
        for d in decoded:
            if d.type == 'CODE39':
                result_text = d.data.decode('utf-8')
                result_var.set(f"Mã đọc được: {result_text}")
                btn_copy.config(state='normal')
                return

        result_var.set("❌ Không tìm thấy mã Code39 trong ảnh.")
        btn_copy.config(state='disabled')

    except Exception as e:
        messagebox.showerror("Lỗi", f"Không thể xử lý ảnh:\n{e}")
        btn_copy.config(state='disabled')


def copy_to_clipboard():
    text = result_var.get().replace("Mã đọc được: ", "")
    if text:
        root.clipboard_clear()
        root.clipboard_append(text)
        root.update()

# GUI
root = tk.Tk()
root.title("📥 Paste Ảnh → Quét Code39")
root.geometry("450x350")
root.resizable(False, False)

lbl_instr = tk.Label(root, text="📋 Ctrl+V ảnh có mã Code39 vào ô dưới", font=("Arial", 12))
lbl_instr.pack(pady=10)

# Textbox giả để nhận sự kiện Ctrl+V
text_paste = tk.Text(root, height=4, width=40)
text_paste.pack()
text_paste.insert(tk.END, "👉 Dán ảnh vào đây (Ctrl+V)...")
text_paste.bind("<Control-v>", handle_paste)
text_paste.bind("<Command-v>", handle_paste)  # macOS
text_paste.focus()

# Hiển thị ảnh preview
img_label = tk.Label(root)
img_label.pack(pady=10)

# Hiển thị kết quả
result_var = tk.StringVar()
lbl_result = tk.Label(root, textvariable=result_var, wraplength=400, font=("Arial", 11), fg='blue')
lbl_result.pack(pady=5)

# Nút Copy
btn_copy = tk.Button(root, text="📎 Copy mã", font=("Arial", 10), command=copy_to_clipboard, state='disabled')
btn_copy.pack(pady=5)

root.mainloop()
