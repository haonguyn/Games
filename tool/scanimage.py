import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk, ImageGrab
import pytesseract
import cv2
import numpy as np

# Nếu dùng Windows, cần chỉ định đường dẫn Tesseract (thay đường dẫn của bạn nếu cần):
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

def process_image(pil_image):
    image = cv2.cvtColor(np.array(pil_image), cv2.COLOR_RGB2BGR)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # Các bước tiền xử lý để cải thiện khả năng nhận dạng
    # 1. Tăng độ tương phản (có thể thử các giá trị khác nhau)
    alpha = 2.0  # Hệ số tương phản (1.0 là không đổi)
    beta = 0    # Độ sáng (0 là không đổi)
    adjusted = cv2.convertScaleAbs(gray, alpha=alpha, beta=beta)

    # 2. Áp dụng ngưỡng nhị phân để làm nổi bật chữ số
    _, thresh = cv2.threshold(adjusted, 100, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)

    # 3. Loại bỏ nhiễu nhỏ (nếu cần)
    kernel = np.ones((2, 2), np.uint8)
    opening = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, kernel, iterations=1)

    # Chỉ định cấu hình để chỉ nhận dạng chữ số
    config = '--psm 6 outputbase digits'
    text = pytesseract.image_to_string(opening, config=config)

    cleaned_text = text.replace("*", "").replace(" ", "").strip()

    result_text.delete("1.0", tk.END)
    result_text.insert(tk.END, cleaned_text)

def paste_image():
    try:
        img = ImageGrab.grabclipboard()
        if isinstance(img, Image.Image):
            img_tk = ImageTk.PhotoImage(img)
            image_label.configure(image=img_tk)
            image_label.image = img_tk
            process_image(img)
        else:
            messagebox.showerror("Lỗi", "Không có ảnh nào trong clipboard.")
    except Exception as e:
        messagebox.showerror("Lỗi", f"Lỗi xử lý ảnh: {e}")

def copy_result():
    text = result_text.get("1.0", tk.END).strip()
    root.clipboard_clear()
    root.clipboard_append(text)
    root.update()  # giữ clipboard sau khi app đóng

# Tạo giao diện chính
root = tk.Tk()
root.title("OCR từ ảnh clipboard")

tk.Button(root, text="📋 Paste ảnh từ clipboard", command=paste_image).pack(pady=10)

image_label = tk.Label(root)
image_label.pack()

tk.Label(root, text="📄 Kết quả (chỉ chữ số):").pack(pady=(10, 0))

result_text = tk.Text(root, height=3, width=40, wrap=tk.WORD)
result_text.pack(pady=5)

tk.Button(root, text="📌 Copy kết quả", command=copy_result).pack(pady=10)

root.mainloop()