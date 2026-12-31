import tkinter as tk
from tkinter import messagebox

responses = {}
active = False

root = tk.Tk()
root.title("Sol | Reply Manager")
root.geometry("520x600")
root.configure(bg="#151515")

def add_response():
    name = category.get().strip()
    reply = response.get().strip()

    if not name or not reply:
        messagebox.showwarning("تنبيه", "اكتب اسم القائمة والرد")
        return

    responses.setdefault(name, []).append(reply)
    refresh()
    response.delete(0, tk.END)

def refresh():
    items.delete(0, tk.END)
    for category_name, replies in responses.items():
        items.insert(tk.END, f"{category_name} ({len(replies)} ردود)")

def toggle():
    global active
    active = not active
    status.config(
        text="مفعّل" if active else "متوقف",
        fg="#00ff88" if active else "#ff5555"
    )

tk.Label(
    root, text="SOL REPLY MANAGER",
    font=("Arial", 20, "bold"),
    fg="white", bg="#151515"
).pack(pady=25)

tk.Label(root, text="Discord User ID",
         fg="white", bg="#151515").pack()

user_id = tk.Entry(root, width=40)
user_id.pack(pady=8)

tk.Label(root, text="اسم القائمة",
         fg="white", bg="#151515").pack()

category = tk.Entry(root, width=40)
category.pack(pady=8)

tk.Label(root, text="الرد المحفوظ",
         fg="white", bg="#151515").pack()

response = tk.Entry(root, width=40)
response.pack(pady=8)

tk.Button(
    root, text="إضافة الرد",
    command=add_response,
    bg="#303030", fg="white",
    width=25
).pack(pady=12)

items = tk.Listbox(
    root, width=48, height=12,
    bg="#222222", fg="white"
)
items.pack(pady=15)

status = tk.Label(
    root, text="متوقف",
    font=("Arial", 14, "bold"),
    fg="#ff5555", bg="#151515"
)
status.pack(pady=10)

tk.Button(
    root, text="تشغيل / إيقاف",
    command=toggle,
    bg="#444444", fg="white",
    width=25
).pack(pady=10)

root.mainloop()
