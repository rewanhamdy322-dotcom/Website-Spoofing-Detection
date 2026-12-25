
import tkinter as tk
from tkinter import messagebox
import urllib.parse
import re
from logic import analyze_link
def on_check():
    url = entry.get()
    result = analyze_link(url)
    
    if "خطر" in result:
        messagebox.showwarning("نتيجة الفحص", result)
    else:
        messagebox.showinfo("نتيجة الفحص", result)
root = tk.Tk()
root.title("WebShield - كاشف الروابط المزيفة")
root.geometry("500x300")
root.configure(bg="#2c3e50") 
title_label = tk.Label(root, text="أداة WebShield للفحص الأمني", font=("Arial", 16, "bold"), fg="white", bg="#2c3e50")
title_label.pack(pady=20)
entry_label = tk.Label(root, text="أدخل الرابط المراد فحصه:", font=("Arial", 12), fg="white", bg="#2c3e50")
entry_label.pack()
entry = tk.Entry(root, width=50, font=("Arial", 12))
entry.pack(pady=10)
check_button = tk.Button(root, text="فحص الرابط", font=("Arial", 12, "bold"), bg="#e74c3c", fg="white", command=on_check, padx=20, pady=5)
check_button.pack(pady=15)
root.mainloop()