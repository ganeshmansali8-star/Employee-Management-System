import os
import time
import re
import subprocess
import tkinter as tk
from tkinter import ttk, messagebox
from PIL import Image, ImageTk
from tkcalendar import DateEntry
import mysql.connector
try:
    db = mysql.connector.connect(host="localhost", user="root", password="", database="empsys")
    cursor = db.cursor()
except Exception as e:
    tk.messagebox.showerror("DB Error", f"Could not connect to database: {e}")
    raise SystemExit
root = tk.Tk()
dash = None
open_windows = []
def backup_db():
    try:
        backup_file = f"backup_{time.strftime('%Y%m%d_%H%M%S')}.sql"
        mysqldump_path = r"C:\wamp\bin\mysql\mysql5.5.8\bin\mysqldump.exe"
        if os.path.exists(mysqldump_path):
            cmd = [mysqldump_path, "-u", "root", "--add-drop-database", "--databases", "empsys"]
        else:
            cmd = ["mysqldump", "-u", "root", "--add-drop-database", "--databases", "empsys"]
        with open(backup_file, "w", encoding="utf-8") as f:
            subprocess.run(cmd, stdout=f, check=True)
    except Exception as e:
        try:
            messagebox.showwarning("Backup Warning", f"Database backup failed: {e}")
        except:
            pass
def validate_field(field_name, value):
    from datetime import datetime, date
    import re

    field_name = str(field_name).lower()  # 👈 ensure lowercase

    if value is None:
        value = ""
    value = str(value).strip()
    if not value:
        return f"{field_name} cannot be empty"

    if "email" in field_name:
        regex = r'^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$'
        if not re.fullmatch(regex, value):
            return "Invalid email format"
        if ".." in value or value.startswith(".") or value.endswith(".") or value.endswith("@"):
            return "Invalid email format"

    if "phone" in field_name:
        if not (value.isdigit() and len(value) == 10):
            return "Phone number must be exactly 10 digits"

    if any(x in field_name for x in ["amount", "balance", "duration"]):
        try:
            if float(value) < 0:
                return f"{field_name} cannot be negative"
        except:
            return f"{field_name} must be a number"

    if "doj" in field_name:
        try:
            if isinstance(value, date):
                doj_date = value
            else:
                doj_date = datetime.strptime(value, "%Y-%m-%d").date()

            today = date.today()
            if doj_date > today:
                return f"{field_name} cannot be a future date"
            if doj_date.year < 1900:
                return f"{field_name} year must be >= 1900"

        except:
            return "Invalid date format. Use YYYY-MM-DD"

    if "id" in field_name:
        if len(value) > 20:
            return f"{field_name} cannot exceed 20 characters"

    return None

def logout(win=None):
    global dash
    if dash and dash.winfo_exists():
        try: dash.destroy()
        except: pass
        dash = None
    for w in open_windows[:]:
        try: w.destroy()
        except: pass
        if w in open_windows: open_windows.remove(w)
    root.deiconify()
    root.update()
    password_entry.config(validate="none")
    user_entry.delete(0, tk.END)
    password_entry.delete(0, tk.END)
    error_label.config(text="")
    password_entry.config(show="•")
    password_entry.config(validate="key")
    user_entry.focus_set()
def crud_window(title, fields, table, columns, pk, colors):
    win = tk.Toplevel()
    win.title(f"{title} Management")
    win.state("zoomed")
    open_windows.append(win)
    header = tk.Frame(win,bg=colors[0],height=60); header.pack(fill="x")
    tk.Label(header,text=f"{title} Management",bg=colors[0],fg="white",
             font=("Segoe UI",16,"bold")).pack(side="left", padx=20)
    tk.Button(header,text="Logout",bg=colors[0],fg="white",bd=0,
              relief="flat",cursor="hand2",font=("Segoe UI",10,"bold"),
              command=lambda:logout(win)).pack(side="right", padx=20)
    search_frame = tk.Frame(win,bg="white",pady=8); search_frame.pack(fill="x", padx=20)
    tk.Label(search_frame,text=f"Search {fields[0]}:",bg="white", font=("Segoe UI",10,"bold")).pack(side="left")
    search_entry = tk.Entry(search_frame,width=25,font=("Segoe UI",10)); search_entry.pack(side="left", padx=6)
    def search_by_id():
        sid = search_entry.get().strip()
        if not sid: messagebox.showerror("Error","Enter ID"); return
        id_box.set(sid); autofill()
    tk.Button(search_frame,text="Search",bg=colors[1],fg="white",font=("Segoe UI",10,"bold"),
              command=search_by_id).pack(side="left", padx=6)
    container = tk.Frame(win,bg="white"); container.pack(fill="both",expand=True,padx=20,pady=10)
    form_card = tk.Frame(container,bg="white",bd=1,relief="solid"); form_card.pack(side="left",fill="y",padx=10,pady=10,ipadx=10,ipady=10)
    tk.Label(form_card,text="Details",bg="white",font=("Segoe UI",12,"bold")).grid(row=0,columnspan=2,pady=5)
    entries={}
    tk.Label(form_card,text=fields[0],bg="white").grid(row=1,column=0,sticky="w",pady=5,padx=5)
    id_box = ttk.Combobox(form_card,width=28)
    id_box.grid(row=1,column=1,pady=5,padx=5)
    for i, field in enumerate(fields[1:],start=2):
        tk.Label(form_card,text=field,bg="white").grid(row=i,column=0,sticky="w",pady=5,padx=5)
        if "DOJ" in field: entry = DateEntry(form_card,date_pattern='yyyy-mm-dd',width=28,font=("Segoe UI",10))
        else: entry=tk.Entry(form_card,width=30,bd=1,relief="solid",font=("Segoe UI",10))
        entry.grid(row=i,column=1,pady=5,padx=5)
        entries[columns[i-1]]=entry
    def autofill(event=None):
        sid = id_box.get().strip()
        if sid:
            try:
                cursor.execute(f"SELECT * FROM {table} WHERE {pk}=%s",(sid,))
                row = cursor.fetchone()
                if row:
                    for col,val in zip(columns[1:],row[1:]):
                        if col=="doj": entries[col].set_date(val)
                        else:
                            entries[col].delete(0,tk.END)
                            entries[col].insert(0,str(val))
            except Exception as e: messagebox.showerror("DB Error",str(e))
    id_box.bind("<<ComboboxSelected>>",autofill)
    btn_frame = tk.Frame(form_card,bg="white"); btn_frame.grid(row=len(fields)+1,columnspan=2,pady=10)

    def refresh_ids():
        try:
            cursor.execute(f"SELECT {pk} FROM {table}")
            id_box["values"]=[str(r[0]) for r in cursor.fetchall()]
        except Exception as e: messagebox.showerror("DB Error",str(e))

    def add_record():
        sid=id_box.get().strip()
        err = validate_field(fields[0],sid)
        if err: messagebox.showerror("Validation Error",err); return
        data=[sid]
        for col in columns[1:]:
            val=entries[col].get().strip() if col!="doj" else entries[col].get_date().strftime('%Y-%m-%d')
            err = validate_field(col,val)
            if err: messagebox.showerror("Validation Error",err); return
            data.append(val)
        q=f"INSERT INTO {table} ({', '.join(columns)}) VALUES ({', '.join(['%s']*len(columns))})"
        try:
            cursor.execute(q,tuple(data)); db.commit(); backup_db()
            messagebox.showinfo("Success",f"{title} added successfully!"); refresh_ids(); search_records()
        except Exception as e: messagebox.showerror("DB Error",str(e))

    def update_record():
        sid=id_box.get().strip()
        if not sid: messagebox.showerror("Error","Select an ID"); return
        data=[]
        for col in columns[1:]:
            val=entries[col].get().strip() if col!="doj" else entries[col].get_date().strftime('%Y-%m-%d')
            err = validate_field(col,val)
            if err: messagebox.showerror("Validation Error",err); return
            data.append(val)
        q=f"UPDATE {table} SET {', '.join([f'{col}=%s' for col in columns[1:]])} WHERE {pk}=%s"
        try:
            cursor.execute(q,tuple(data)+(sid,)); db.commit(); backup_db()
            messagebox.showinfo("Success",f"{title} updated successfully!"); search_records()
        except Exception as e: messagebox.showerror("DB Error",str(e))

    def delete_record():
        sid=id_box.get().strip()
        if not sid: messagebox.showerror("Error","Select an ID"); return
        try:
            cursor.execute(f"DELETE FROM {table} WHERE {pk}=%s",(sid,))
            db.commit(); backup_db()
            messagebox.showinfo("Success",f"{title} deleted successfully!")
            id_box.set("")
            for e in entries.values():
                if isinstance(e, DateEntry): e.set_date('2025-01-01')
                else: e.delete(0,tk.END)
            refresh_ids(); search_records()
        except Exception as e: messagebox.showerror("DB Error",str(e))

    for i,(txt,cmd) in enumerate([("Add",add_record),("Update",update_record),("Delete",delete_record)]):
        tk.Button(btn_frame,text=txt,bg=colors[1],fg="white",width=12,relief="flat",cursor="hand2",
                  font=("Segoe UI",10,"bold"),command=cmd).grid(row=0,column=i,padx=8)
    table_card = tk.Frame(container,bg="white",bd=1,relief="solid"); table_card.pack(side="right",fill="both",expand=True,padx=10,pady=10)
    tk.Label(table_card,text="Records",bg="white",font=("Segoe UI",12,"bold")).pack(anchor="w",padx=10,pady=5)
    table_frame=tk.Frame(table_card,bg="white"); table_frame.pack(fill="both",expand=True,padx=10,pady=5)
    tree=ttk.Treeview(table_frame,columns=columns,show="headings",height=20); tree.pack(side="left",fill="both",expand=True)
    vsb=ttk.Scrollbar(table_frame,orient="vertical",command=tree.yview); vsb.pack(side="right",fill="y"); tree.configure(yscrollcommand=vsb.set)
    hsb=ttk.Scrollbar(table_card,orient="horizontal",command=tree.xview); hsb.pack(fill="x"); tree.configure(xscrollcommand=hsb.set)
    for col,label in zip(columns,fields): tree.heading(col,text=label); tree.column(col,anchor="center",width=120)
    def refresh_tree(rows):
        for i in tree.get_children(): tree.delete(i)
        for r in rows: tree.insert("", "end", values=r)

    def search_records():
        try: cursor.execute(f"SELECT * FROM {table}"); rows=cursor.fetchall(); refresh_tree(rows)
        except Exception as e: messagebox.showerror("DB Error",str(e))
        refresh_ids()
    search_records()
    tree.bind("<Double-1>", lambda e: id_box.set(tree.item(tree.selection()[0],"values")[0]) or autofill())
def employee_form():
    crud_window("Employee",
                ["Emp ID", "First Name", "Last Name", "Dept ID", "Email", "Phone", "DOJ (YYYY-MM-DD)"],
                "employees",
                ["emp_id", "first_name", "last_name", "dept_id", "email", "phone", "doj"],
                "emp_id",
                ("#4CAF50", "#2E8B57"))

def department_form():
    crud_window("Department",
                ["Dept ID", "Dept Name", "Location"],
                "departments",
                ["dept_id", "dept_name", "location"],
                "dept_id",
                ("#2196F3", "#1E90FF"))

def salary_form():
    crud_window("Salary",
                ["Salary ID", "Emp ID", "Amount"],
                "salaries",
                ["salary_id", "emp_id", "amount"],
                "salary_id",
                ("#FF9800", "#FFB74D"))

def loan_form():
    crud_window("Loan",
                ["Loan ID", "Emp ID", "Loan Amount", "Duration (Months)", "Balance"],
                "loans",
                ["loan_id", "emp_id", "loan_amount", "duration", "balance"],
                "loan_id",
                ("#9C27B0", "#BA68C8"))
def open_dashboard():
    global dash
    if dash and dash.winfo_exists():
        dash.lift()
        return
    dash = tk.Toplevel()
    dash.title("Employee Management System - Dashboard")
    dash.state("zoomed")
    canvas = tk.Canvas(dash)
    canvas.pack(fill="both", expand=True)
    w, h = dash.winfo_screenwidth(), dash.winfo_screenheight()
    canvas.create_rectangle(0, 0, w, h, fill="#0b6623", outline="")
    canvas.create_rectangle(0, int(h * 0.45), w, h, fill="#38b000", outline="")
    header = tk.Frame(dash, bg="#0b6623", height=70)
    header.place(relx=0, rely=0, relwidth=1)
    tk.Label(header, text="Employee Management System", font=("Segoe UI", 20, "bold"),
             bg="#0b6623", fg="white").pack(side="left", padx=30)
    logout_btn = tk.Button(header, text="Logout", font=("Segoe UI", 12, "bold"), bg="red", fg="white",
                           bd=0, relief="flat", activebackground="#a50000", cursor="hand2",
                           command=lambda: logout())
    logout_btn.pack(side="right", padx=20, pady=12)
    sidebar = tk.Frame(dash, bg="white", width=260)
    sidebar.place(relx=0, rely=0.07, relheight=1)
    nav_items = [
        ("👤 Employees", "#4CAF50", employee_form),
        ("🏢 Departments", "#2196F3", department_form),
        ("💰 Salaries", "#FF9800", salary_form),
        ("💳 Loans", "#9C27B0", loan_form),
    ]
    try:
        logo_img = Image.open("company_logo.png").resize((70, 70))
        logo_tk = ImageTk.PhotoImage(logo_img)
        tk.Label(sidebar, image=logo_tk, bg="white").image = logo_tk
        tk.Label(sidebar, image=logo_tk, bg="white").pack(pady=(18,10))
    except:
        tk.Label(sidebar, text="🏢 Company", font=("Segoe UI", 14, "bold"), bg="white").pack(pady=(18,10))
    def create_nav(text, color, cmd):
        lbl = tk.Label(sidebar, text=text, font=("Segoe UI", 12, "bold"), bg="white", fg=color,
                       anchor="w", padx=18, pady=12, cursor="hand2")
        lbl.pack(fill="x", pady=6)
        lbl.bind("<Enter>", lambda e, l=lbl, c=color: l.config(bg=c, fg="white"))
        lbl.bind("<Leave>", lambda e, l=lbl, c=color: l.config(bg="white", fg=c))
        lbl.bind("<Button-1>", lambda e: cmd())
    for t, c, cmd in nav_items:
        create_nav(t, c, cmd)
    content = tk.Frame(dash, bg="white")
    content.place(relx=0.14, rely=0.12, relwidth=0.82, relheight=0.78)
    try:
        big_logo = Image.open("company_logo.png").resize((220, 220))
        big_logo_tk = ImageTk.PhotoImage(big_logo)
        tk.Label(content, image=big_logo_tk, bg="white").image = big_logo_tk
        tk.Label(content, image=big_logo_tk, bg="white").pack(expand=True)
    except:
        tk.Label(content, text="Welcome to Employee Management System", font=("Segoe UI", 22, "bold"), bg="white").pack(pady=30)
    card_frame = tk.Frame(content, bg="white")
    card_frame.pack(pady=10)
    def make_card(parent, title, clr, cmd):
        c = tk.Frame(parent, bg=clr, width=200, height=110)
        c.pack(side="left", padx=12)
        c.pack_propagate(False)
        tk.Label(c, text=title, bg=clr, fg="white", font=("Segoe UI", 12, "bold")).pack(pady=14)
        tk.Button(c, text="Open", bg="white", fg=clr, bd=0, relief="flat", cursor="hand2", command=cmd).pack()
    for t, c, cmd in nav_items:
        make_card(card_frame, t.split()[1], c, cmd)
    footer = tk.Label(dash, text="© 2025 Created by Ganesh Manasali", font=("Segoe UI", 10), bg="#0b6623", fg="white")
    footer.place(relx=0.5, rely=1, anchor="s", y=-8)
def attempt_login(event=None):
    user = user_entry.get().strip()
    pwd = password_entry.get().strip()
    if not re.match(r'^[A-Za-z0-9.]+$', user):
        error_label.config(text="❌ Username can only contain letters, numbers and .", fg="#b40000")
        return
    if not (pwd.isdigit() and len(pwd) == 4):
        error_label.config(text="❌ Password must be exactly 4 digits", fg="#b40000")
        return
    if user == "ganesh" and pwd == "7422":
        root.withdraw()
        open_dashboard()
    else:
        error_label.config(text="❌ Invalid Username or Password", fg="#b40000")
root.title("Employee Management System - Login")
root.geometry("700x460")
root.resizable(False, False)
canvas = tk.Canvas(root, width=700, height=460)
canvas.pack(fill="both", expand=True)
canvas.create_rectangle(0, 0, 700, 460, fill="#0b6623", outline="")
canvas.create_rectangle(0, 240, 700, 460, fill="#38b000", outline="")
shadow = tk.Frame(root, bg="#999999")
shadow.place(relx=0.5, rely=0.5, anchor="center", width=430, height=320)
card = tk.Frame(root, bg="white")
card.place(relx=0.5, rely=0.5, anchor="center", width=425, height=315)
card.lift()
try:
    logo_img = Image.open("company_logo.png").resize((70,70))
    logo_img_tk = ImageTk.PhotoImage(logo_img)
    logo_lbl = tk.Label(card, image=logo_img_tk, bg="white")
    logo_lbl.image = logo_img_tk
    logo_lbl.pack(pady=(18,6))
except:
    tk.Label(card, text="🏢", font=("Segoe UI", 32), bg="white").pack(pady=(18,6))
tk.Label(card, text="Employee Login", font=("Segoe UI", 16, "bold"), bg="white", fg="#0b6623").pack(pady=(0,6))
uframe = tk.Frame(card, bg="white")
uframe.pack(fill="x", padx=44, pady=(6,2))
tk.Label(uframe, text="👤", bg="white", font=("Segoe UI", 12)).pack(side="left", padx=(0,8))
user_entry = tk.Entry(uframe, font=("Segoe UI", 12), bd=0)
user_entry.pack(side="left", fill="x", expand=True)
tk.Frame(card, bg="#e0e0e0", height=1).pack(fill="x", padx=44, pady=(2,8))
pframe = tk.Frame(card, bg="white")
pframe.pack(fill="x", padx=44, pady=(0,6))
tk.Label(pframe, text="🔒", bg="white", font=("Segoe UI", 12)).pack(side="left", padx=(0,8))
vcmd = (root.register(lambda P: P.isdigit() and len(P) <= 4), "%P")
password_entry = tk.Entry(pframe, font=("Segoe UI", 12), bd=0, show="•",
                          validate="key", validatecommand=vcmd)
password_entry.pack(side="left", fill="x", expand=True)
def toggle_password():
    if password_entry.cget("show") == "•":
        password_entry.config(show="")
        toggle_btn.config(text="🙈")
    else:
        password_entry.config(show="•")
        toggle_btn.config(text="👁️")
toggle_btn = tk.Button(pframe, text="👁️", bg="white", fg="black", bd=0,
                       relief="flat", cursor="hand2", command=toggle_password)
toggle_btn.pack(side="right", padx=(6,0))
tk.Frame(card, bg="#e0e0e0", height=1).pack(fill="x", padx=44, pady=(2,10))
error_label = tk.Label(card, text="", font=("Segoe UI", 10), bg="white", fg="#b40000")
error_label.pack()
def on_enter(e): login_btn.config(bg="#0b6623")
def on_leave(e): login_btn.config(bg="#38b000")
login_btn = tk.Button(card, text="Login", font=("Segoe UI", 12, "bold"),
                      bg="#38b000", fg="white", bd=0, relief="flat",
                      activebackground="#0b6623", cursor="hand2", width=22,
                      command=attempt_login)
login_btn.pack(pady=12)
login_btn.bind("<Enter>", on_enter)
login_btn.bind("<Leave>", on_leave)
footer = tk.Label(root, text="© 2025 Employee Management System",
                  bg="#0b6623", fg="white", font=("Segoe UI", 9))
footer.place(relx=0.5, rely=1, anchor="s", y=-8)
root.bind("<Return>", attempt_login)
root.mainloop()
