import tkinter as tk
from tkinter import messagebox, scrolledtext
import yagmail
from datetime import datetime
import os

# Get the directory of the current script file
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TEMPLATE_PATH = os.path.join(BASE_DIR, "receipt_template.html")
LOG_FILE = os.path.join(BASE_DIR, "email_log.txt")

template_html = ""

def load_template():
    global template_html
    try:
        with open(TEMPLATE_PATH, "r", encoding="utf-8") as file:
            template_html = file.read()
        messagebox.showinfo("Template Loaded", "Receipt template reloaded successfully.")
    except Exception as e:
        messagebox.showerror("Error", f"Failed to load template:\n{e}")

def log_email(to_email, product, price):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_entry = f"{timestamp} | To: {to_email} | Product: {product} | Price: ৳{price}\n"
    with open(LOG_FILE, "a", encoding="utf-8") as log_file:
        log_file.write(log_entry)

def send_email():
    global template_html
    to_email = email_entry.get().strip()
    product = product_entry.get().strip()
    price = price_entry.get().strip()
    order_id = order_id_entry.get().strip()
    date = date_entry.get().strip()
    product_img = product_img_entry.get().strip()
    custom_msg = message_entry.get("1.0", "end").strip()

    if not all([to_email, product, price, order_id, date]):
        messagebox.showerror("Error", "Please fill in all required fields.")
        return

    try:
        html = template_html

        html = html.replace("{{PRODUCT_NAME}}", product)
        html = html.replace("{{PRICE}}", price)
        html = html.replace("{{ORDER_ID}}", order_id)
        html = html.replace("{{DATE}}", date)
        html = html.replace("{{CUSTOM_MESSAGE}}", custom_msg.replace("\n", "<br>"))

        if product_img:
            img_tag = f'''
            <tr>
              <td align="center" style="padding: 25px 0;">
                <img src="{product_img}" alt="{product}" style="width:400px; max-width:100%; border:1px solid #ccc; border-radius:12px; box-shadow:0 4px 8px rgba(0,0,0,0.1);" />
              </td>
            </tr>
            '''
        else:
            img_tag = ''
        html = html.replace("{{PRODUCT_IMAGE}}", img_tag)

        yag = yagmail.SMTP(user="volarithmmart@gmail.com", password="nqzh szzh nmfi etbc")
        yag.send(
            to=to_email,
            subject=f"Your Volarithm Receipt for {product}",
            contents=html
        )

        log_email(to_email, product, price)
        messagebox.showinfo("Success", f"Receipt sent to {to_email}")

    except Exception as e:
        messagebox.showerror("Error", str(e))

def view_log():
    if not os.path.exists(LOG_FILE):
        messagebox.showinfo("Log Empty", "No email log found yet.")
        return

    log_window = tk.Toplevel(root)
    log_window.title("Email Send Log")
    log_window.geometry("600x400")

    st = scrolledtext.ScrolledText(log_window, font=("Segoe UI", 12))
    st.pack(expand=True, fill="both")

    with open(LOG_FILE, "r", encoding="utf-8") as f:
        content = f.read()

    st.insert("1.0", content)
    st.config(state="disabled")

root = tk.Tk()
root.title("Volarithm Receipt Sender")
root.geometry("700x800")
root.minsize(650, 750)

def center_window(win):
    win.update_idletasks()
    width = win.winfo_width()
    height = win.winfo_height()
    x = (win.winfo_screenwidth() // 2) - (width // 2)
    y = (win.winfo_screenheight() // 2) - (height // 2)
    win.geometry(f"{width}x{height}+{x}+{y}")

center_window(root)

frame = tk.Frame(root, padx=40, pady=30)
frame.pack(expand=True, fill="both")

label_font = ("Segoe UI", 16)
entry_font = ("Segoe UI", 14)
btn_font = ("Segoe UI", 18, "bold")

tk.Label(frame, text="Customer Email", font=label_font).grid(row=0, column=0, sticky="w", pady=12)
email_entry = tk.Entry(frame, width=40, font=entry_font)
email_entry.grid(row=0, column=1, pady=12)

tk.Label(frame, text="Product Name", font=label_font).grid(row=1, column=0, sticky="w", pady=12)
product_entry = tk.Entry(frame, width=40, font=entry_font)
product_entry.grid(row=1, column=1, pady=12)

tk.Label(frame, text="Price", font=label_font).grid(row=2, column=0, sticky="w", pady=12)
price_entry = tk.Entry(frame, width=40, font=entry_font)
price_entry.grid(row=2, column=1, pady=12)

tk.Label(frame, text="Order ID", font=label_font).grid(row=3, column=0, sticky="w", pady=12)
order_id_entry = tk.Entry(frame, width=40, font=entry_font)
order_id_entry.grid(row=3, column=1, pady=12)

tk.Label(frame, text="Date (YYYY-MM-DD)", font=label_font).grid(row=4, column=0, sticky="w", pady=12)
date_entry = tk.Entry(frame, width=40, font=entry_font)
date_entry.insert(0, datetime.now().strftime("%Y-%m-%d"))
date_entry.grid(row=4, column=1, pady=12)

tk.Label(frame, text="Product Image URL (optional)", font=label_font).grid(row=5, column=0, sticky="w", pady=12)
product_img_entry = tk.Entry(frame, width=40, font=entry_font)
product_img_entry.grid(row=5, column=1, pady=12)

tk.Label(frame, text="Custom Message (optional)", font=label_font).grid(row=6, column=0, sticky="nw", pady=12)
message_entry = tk.Text(frame, width=40, height=4, font=entry_font)
message_entry.grid(row=6, column=1, pady=12)

send_btn = tk.Button(frame, text="Send Receipt", font=btn_font, bg="#004080", fg="white", padx=10, pady=10, command=send_email)
send_btn.grid(row=7, column=0, columnspan=2, pady=15, sticky="ew")

refresh_btn = tk.Button(frame, text="Refresh Template", font=("Segoe UI", 12, "bold"), bg="#888", fg="white", padx=10, pady=8, command=load_template)
refresh_btn.grid(row=8, column=0, columnspan=2, pady=5, sticky="ew")

log_btn = tk.Button(frame, text="View Email Log", font=("Segoe UI", 12, "bold"), bg="#444", fg="white", padx=10, pady=8, command=view_log)
log_btn.grid(row=9, column=0, columnspan=2, pady=5, sticky="ew")

frame.columnconfigure(1, weight=1)

# Load template initially when app starts
load_template()

root.mainloop()
