import tkinter as tk
from tkinter import messagebox, simpledialog

# --- دوال النظام ---

def login_action():
    user = user_entry.get()
    password = pass_entry.get()
    # بيانات الدخول
    if user == "ghaleb" and password == "2010":
        login_frame.pack_forget()
        show_store_frame()
    else:
        messagebox.showerror("خطأ في الدخول", "عذراً، اسم المستخدم أو كلمة المرور غير صحيحة")

def ask_quantity(item_name, item_price):
    # نافذة منبثقة لطلب الكمية
    quantity = simpledialog.askinteger("الكمية", f"كم قطعة تريد من {item_name}؟", minvalue=1, maxvalue=50)
    if quantity:
        total = quantity * item_price
        messagebox.showinfo("تمت الإضافة", f"تم إضافة {quantity} من {item_name}\nالقيمة: {total} JOD")

def send_order():
    # رسالة النجاح النهائية
    messagebox.showinfo("نظام الذنيبات", "تم إرسال الطلب بنجاح!\nشكراً لتعاملك مع مؤسسة غالب مراد الذنيبات.")

def show_store_frame():
    store_frame.pack(fill="both", expand=True)

# --- إعداد النافذة الرئيسية ---
root = tk.Tk()
root.title("مؤسسة غالب مراد الذنيبات لقطع السيارات")
root.geometry("500x700")
root.configure(bg="white")

# --- 1. شاشة تسجيل الدخول ---
login_frame = tk.Frame(root, bg="white")
login_frame.pack(pady=40)

# شعار نصي فخم
tk.Label(login_frame, text="غالب مراد الذنيبات", font=("Arial", 26, "bold"), bg="white", fg="#1B5E20").pack()
tk.Label(login_frame, text="للتجارة والاستيراد - قطع سيارات", font=("Arial", 12), bg="white", fg="#4CAF50").pack(pady=(0, 20))

tk.Frame(login_frame, height=2, width=350, bg="#2E7D32").pack(pady=10) # خط جمالي

# حقول الدخول
tk.Label(login_frame, text="اسم المستخدم", bg="white", font=("Arial", 10, "bold")).pack(pady=(20, 0))
user_entry = tk.Entry(login_frame, font=("Arial", 12), bd=1, relief="solid", justify="center")
user_entry.pack(pady=5, ipady=5)

tk.Label(login_frame, text="كلمة المرور", bg="white", font=("Arial", 10, "bold")).pack(pady=(10, 0))
pass_entry = tk.Entry(login_frame, show="*", font=("Arial", 12), bd=1, relief="solid", justify="center")
pass_entry.pack(pady=5, ipady=5)

login_btn = tk.Button(login_frame, text="دخول للنظام", bg="#2E7D32", fg="white", font=("Arial", 12, "bold"), 
                      width=20, command=login_action, cursor="hand2", bd=0, pady=10)
login_btn.pack(pady=40)

# --- 2. شاشة المتجر ---
store_frame = tk.Frame(root, bg="white")

# ترويسة المتجر
header_frame = tk.Frame(store_frame, bg="#1B5E20", pady=20)
header_frame.pack(fill="x")

tk.Label(header_frame, text="متجر السيد غالب الذنيبات", font=("Arial", 18, "bold"), bg="#1B5E20", fg="white").pack()

# قائمة البيانات (الاسم، السعر كـ رقم للحساب)
parts_data = [
    ("فحمات فرامل أمامية", 25),
    ("فلتر زيت أصلي", 7),
    ("بواجي (طقم 4 حبات)", 18),
    ("مساعدات هيدروليك", 65),
    ("بطارية 70 أمبير", 55),
    ("رديتر ماء فورد", 45),
    ("طقم مرايا جانبي", 30)
]

# منطقة عرض القطع
items_area = tk.Frame(store_frame, bg="white")
items_area.pack(fill="both", expand=True, pady=10)

for name, price in parts_data:
    item_row = tk.Frame(items_area, bg="#F9F9F9", bd=0)
    item_row.pack(fill="x", padx=15, pady=5)
    
    # تفاصيل المنتج (يمين)
    tk.Label(item_row, text=name, bg="#F9F9F9", font=("Arial", 11, "bold"), anchor="w").pack(side="right", padx=10, pady=15)
    tk.Label(item_row, text=f"{price} JOD", bg="#F9F9F9", fg="#2E7D32", font=("Arial", 11)).pack(side="right", padx=10)
    
    # زر الإضافة (يسار)
    tk.Button(item_row, text="إضافة للطلب", bg="#4CAF50", fg="white", font=("Arial", 9, "bold"),
              command=lambda n=name, p=price: ask_quantity(n, p), bd=0, padx=15, pady=5, cursor="hand2").pack(side="left", padx=10)

# زر الإرسال النهائي في الأسفل
footer_btn = tk.Button(store_frame, text="إرسال الطلب بنجاح ✔", bg="#1B5E20", fg="white", 
                       font=("Arial", 14, "bold"), pady=15, command=send_order, cursor="hand2", bd=0)
footer_btn.pack(fill="x", side="bottom")

root.mainloop()
