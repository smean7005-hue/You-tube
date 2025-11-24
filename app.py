import tkinter as tk
from tkinter import ttk

def submit_data():
    print("បញ្ចូលទិន្នន័យ...")

def view_summary():
    print("ចូលសរុបទិន្នន័យ...")

# បង្កើតផ្ទាំងកម្មវិធី
root = tk.Tk()
root.title("ទិន្នន័យ You Tube")
root.geometry("400x350")

# ចំណងជើង (Title)
title_label = tk.Label(root, text="ទិន្នន័យ You Tube", font=("Hanuman", 16, "bold"), fg="red")
title_label.pack(pady=10)

# Box ឈ្មោះ
tk.Label(root, text="ឈ្មោះ", font=("Hanuman", 10)).pack(anchor="w", padx=20)
entry_name = tk.Entry(root, font=("Hanuman", 10))
entry_name.pack(fill="x", padx=20, pady=5)

# Box ថ្ងៃខែឆ្នាំ
tk.Label(root, text="ថ្ងៃខែឆ្នាំ", font=("Hanuman", 10)).pack(anchor="w", padx=20)
entry_date = tk.Entry(root, font=("Hanuman", 10))
entry_date.pack(fill="x", padx=20, pady=5)
# (ចំណាំ: Python ធម្មតាមិនមាន Calendar ស្រាប់ទេ ត្រូវប្រើ Entry ធម្មតា ឬ library បន្ថែម)

# Box សូមដាក់ Link
tk.Label(root, text="សូមដាក់ Link", font=("Hanuman", 10)).pack(anchor="w", padx=20)
entry_link = tk.Entry(root, font=("Hanuman", 10))
entry_link.pack(fill="x", padx=20, pady=5)

# ប៉ូតុង បញ្ចូលទិន្នន័យ
btn_submit = tk.Button(root, text="បញ្ចូលទិន្នន័យ", bg="red", fg="white", font=("Hanuman", 10), command=submit_data)
btn_submit.pack(fill="x", padx=20, pady=10)

# ប៉ូតុង ចូលសរុបទិន្នន័យ
btn_summary = tk.Button(root, text="ចូលសរុបទិន្នន័យ", bg="gray", fg="white", font=("Hanuman", 10), command=view_summary)
btn_summary.pack(fill="x", padx=20)

root.mainloop()