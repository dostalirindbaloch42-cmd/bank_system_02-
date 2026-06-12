import tkinter as tk
from tkinter import messagebox  # Popup dialogs k liye

# ============================================================
# BACKEND CLASSES — Ye wahi classes hain jo aapne banai hain
# Inhe seedha is file mein likha hai taake alag files ki
# zaroorat na pade — sirf yahi file run karo sab chalega
# ============================================================


class Account:
    def __init__(self, account_number, balance, pin, account_type, status):
        self.account_number = account_number
        self.balance = balance
        self.pin = pin
        self.account_type = account_type
        self.status = status
        self.transactions = []
        if balance > 0:
            self.transactions.append(f"Account opened with: {balance}")

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            self.transactions.append(
                f"Deposited {amount} | Balance: {self.balance}")
            return True
        return False

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            self.transactions.append(
                f"Withdrawn {amount} | Balance: {self.balance}")
            return True
        return False

    def transfer(self, receiver_account, amount):
        if amount <= self.balance:
            self.balance -= amount
            receiver_account.balance += amount
            self.transactions.append(
                f"Transferred {amount} to {receiver_account.account_number} | Balance: {self.balance}")
            receiver_account.transactions.append(
                f"Received {amount} from {self.account_number} | Balance: {receiver_account.balance}")
            return True
        return False

    def check_balance(self):
        return self.balance

    def verify_pin(self, entered_pin):
        return self.pin == entered_pin

    def show_transactions(self):
        return self.transactions


class Customer:
    def __init__(self, name, phone_number, cnic, account_object):
        self.name = name
        self.phone_number = phone_number
        self.cnic = cnic
        self.account_object = account_object

    def update_phone_number(self, new_number):
        self.phone_number = new_number


class Bank:
    def __init__(self, bank_name):
        self.bank_name = bank_name
        self.customers = []
        self.accounts = []

    def create_account(self, account_object):
        self.accounts.append(account_object)

    def search_account(self, account_number):
        for acc in self.accounts:
            if acc.account_number == account_number:
                return acc
        return None

    def delete_account(self, account_number):
        for acc in self.accounts:
            if acc.account_number == account_number:
                self.accounts.remove(acc)
                return True
        return False

    def total_bank_balance(self):
        return sum(acc.balance for acc in self.accounts)


class Admin:
    def __init__(self, username, password):
        self.username = username
        self.password = password

    def block_account(self, bank, account_number):
        account = bank.search_account(account_number)
        if account:
            account.status = "Blocked"
            return True
        return False

    def unblock_account(self, bank, account_number):
        account = bank.search_account(account_number)
        if account:
            account.status = "Active"
            return True
        return False


# ============================================================
# BANK aur ADMIN KE OBJECTS — Ye global hain, sab jagah use honge
# ============================================================
# Bank ka ek object — customers aur accounts yahan store honge
bank = Bank("State Bank")
admin = Admin("admin123", "password123")  # Admin ka object — login k liye

# ============================================================
# COLORS aur FONTS — Ek jagah define, sab jagah use
# ============================================================
BG = "#0a0f1e"   # Dark navy — main background
CARD = "#111827"   # Thoda lighter — cards/frames k liye
GOLD = "#c9a84c"   # Gold — bank feel
GOLD_H = "#e8c36a"   # Gold hover
TEXT = "#e8dcc8"   # Cream — main text
MUTED = "#6b7280"   # Grey — secondary text
GREEN = "#10b981"   # Green — success
RED = "#ef4444"   # Red — error/exit
BORDER = "#1f2937"   # Dark border
INPUT_BG = "#1f2937"   # Input field background
INPUT_FG = "#e8dcc8"   # Input field text

F_TITLE = ("Georgia", 20, "bold")     # Bade headings
F_SUB = ("Georgia", 11, "italic")   # Subtitle
F_BTN = ("Courier", 11, "bold")     # Buttons
F_LABEL = ("Courier", 10)             # Labels
F_INPUT = ("Courier", 11)             # Input fields
F_SMALL = ("Courier", 8)              # Footer


# ============================================================
# HELPER FUNCTIONS — Baar baar kaam aane wale kaam
# ============================================================

def clear_window(win):
    """Window ke andar sab widgets hata do — naya content daalne k liye"""
    for widget in win.winfo_children():
        widget.destroy()


def make_window(title, w=500, h=600):
    """Nayi centered window banao"""
    win = tk.Toplevel()         # Toplevel = main window k upar nayi window
    win.title(title)
    win.geometry(f"{w}x{h}")
    win.resizable(False, False)
    win.configure(bg=BG)
    win.grab_set()              # Jab tak ye window khuli hai, baaki window click na ho sake
    # Center karo screen pe
    win.update_idletasks()
    x = (win.winfo_screenwidth() // 2) - (w // 2)
    y = (win.winfo_screenheight() // 2) - (h // 2)
    win.geometry(f"{w}x{h}+{x}+{y}")
    return win


def make_header(parent, icon, title, subtitle=""):
    """Har window ka upar wala header — icon + title + subtitle"""
    f = tk.Frame(parent, bg=BG)
    f.pack(fill="x", padx=30, pady=(25, 0))
    tk.Label(f, text=icon, font=("Segoe UI Emoji", 28), bg=BG, fg=GOLD).pack()
    tk.Label(f, text=title, font=F_TITLE, bg=BG, fg=GOLD).pack(pady=(4, 0))
    if subtitle:
        tk.Label(f, text=subtitle, font=F_SUB,
                 bg=BG, fg=MUTED).pack(pady=(2, 0))
    # Gold line
    c = tk.Canvas(f, height=2, bg=BG, highlightthickness=0)
    c.pack(fill="x", pady=(12, 0))
    c.create_line(0, 1, 500, 1, fill=GOLD, width=1)


def make_input(parent, label_text):
    """Label + Entry field banao — input lene k liye"""
    tk.Label(parent, text=label_text, font=F_LABEL, bg=CARD,
             fg=MUTED, anchor="w").pack(fill="x", pady=(8, 2))
    entry = tk.Entry(parent, font=F_INPUT, bg=INPUT_BG, fg=INPUT_FG,
                     insertbackground=GOLD,   # Cursor ka color
                     relief="flat", bd=8)
    entry.pack(fill="x", ipady=6)  # ipady = andar upar-neeche padding
    return entry


def make_btn(parent, text, icon, cmd, color=TEXT, hover_color=GOLD, bg=CARD):
    """Standard button banao with hover effect"""
    def on_enter(e): btn.config(fg=hover_color, bg="#1a2035")
    def on_leave(e): btn.config(fg=color, bg=bg)
    btn = tk.Button(parent, text=f"  {icon}  {text}", font=F_BTN,
                    bg=bg, fg=color, relief="flat", bd=0,
                    cursor="hand2", pady=10, anchor="w", command=cmd,
                    activebackground="#1a2035", activeforeground=GOLD)
    btn.pack(fill="x", pady=3)
    btn.bind("<Enter>", on_enter)
    btn.bind("<Leave>", on_leave)
    # Thin separator
    c = tk.Canvas(parent, height=1, bg=CARD, highlightthickness=0)
    c.pack(fill="x")
    c.create_line(0, 0, 500, 0, fill=BORDER)
    return btn


def show_msg(title, msg, kind="info"):
    """Popup message dikhao — info ya error"""
    if kind == "error":
        messagebox.showerror(title, msg)
    elif kind == "warn":
        messagebox.showwarning(title, msg)
    else:
        messagebox.showinfo(title, msg)


# ============================================================
# 1. CREATE ACCOUNT WINDOW
# ============================================================

def open_create_account():
    """Create Account ki nayi window kholo"""
    win = make_window("Create Account", 480, 850)
    make_header(win, "📋", "CREATE ACCOUNT", "New customer registration")

    # Card frame — form k liye
    card = tk.Frame(win, bg=CARD)
    card.pack(padx=30, pady=20, fill="both", expand=True)
    inner = tk.Frame(card, bg=CARD)
    inner.pack(padx=20, pady=20, fill="both")

    # Input fields
    e_name = make_input(inner, "Full Name")
    e_phone = make_input(inner, "Phone Number")
    e_cnic = make_input(inner, "CNIC")
    e_accno = make_input(inner, "Account Number")
    e_balance = make_input(inner, "Starting Balance (Rs.)")
    e_pin = make_input(inner, "Create PIN")
    e_pin.config(show="●")   # PIN hide karo — dots dikhen

    # Account type dropdown
    tk.Label(inner, text="Account Type", font=F_LABEL, bg=CARD,
             fg=MUTED, anchor="w").pack(fill="x", pady=(8, 2))
    acc_type_var = tk.StringVar(value="Savings")   # Default value
    type_frame = tk.Frame(inner, bg=CARD)
    type_frame.pack(fill="x")
    for t in ["Savings", "Current"]:
        # Radiobutton = ek option select karne k liye
        tk.Radiobutton(type_frame, text=t, variable=acc_type_var, value=t,
                       font=F_LABEL, bg=CARD, fg=TEXT,
                       selectcolor=INPUT_BG,       # Selected hone par background
                       activebackground=CARD).pack(side="left", padx=10)

    def submit():
        """Submit button click hone par ye function chalega"""
        # Saari fields se value lena
        # .get() = entry se text nikalo, .strip() = spaces hato
        name = e_name.get().strip()
        phone = e_phone.get().strip()
        cnic = e_cnic.get().strip()
        accno = e_accno.get().strip()
        balance = e_balance.get().strip()
        pin = e_pin.get().strip()
        atype = acc_type_var.get()

        # Validation — koi field khali na ho
        if not all([name, phone, cnic, accno, balance, pin]):
            show_msg("Error", "Sari fields bharna zaroori hai!", "error")
            return

        try:
            accno = int(accno)      # Account number integer hona chahiye
            balance = float(balance)  # Balance decimal bhi ho sakta hai
            pin = int(pin)        # PIN integer hona chahiye
        except ValueError:
            show_msg(
                "Error", "Account Number, Balance aur PIN sirf numbers mein hone chahiye!", "error")
            return

        # Check karo account number pehle se exist na kare
        if bank.search_account(accno):
            show_msg(
                "Error", f"Account {accno} pehle se exist karta hai!", "error")
            return

        # Account aur Customer objects banana — backend classes use ho rahi hain
        acc = Account(accno, balance, pin, atype, "Active")
        customer_obj = Customer(name, phone, cnic, acc)
        acc.customer = customer_obj          # Account se customer ka reference
        bank.customers.append(customer_obj)  # Bank ki customer list mein add
        bank.create_account(acc)             # Bank ki account list mein add

        show_msg(
            "Success", f"Account Successfully Create Ho Gaya!\nAccount Number: {accno}")
        win.destroy()  # Window band karo

    # Submit button
    tk.Frame(inner, bg=CARD, height=10).pack()  # Thodi space
    sub_btn = tk.Button(inner, text="✔  CREATE ACCOUNT", font=F_BTN,
                        bg=GOLD, fg=BG, relief="flat", cursor="hand2",
                        pady=10, command=submit,
                        activebackground=GOLD_H, activeforeground=BG)
    sub_btn.pack(fill="x", pady=(10, 0))


# ============================================================
# 2. USER LOGIN WINDOW
# ============================================================

def open_user_login():
    """User Login window kholo"""
    win = make_window("User Login", 420, 550)
    make_header(win, "👤", "USER LOGIN", "Enter your credentials")

    card = tk.Frame(win, bg=CARD)
    card.pack(padx=30, pady=25, fill="x")
    inner = tk.Frame(card, bg=CARD)
    inner.pack(padx=20, pady=25, fill="x")

    e_accno = make_input(inner, "Account Number")
    e_pin = make_input(inner, "PIN")
    e_pin.config(show="●")

    def login():
        """Login button click hone par verification"""
        accno = e_accno.get().strip()
        pin = e_pin.get().strip()

        if not accno or not pin:
            show_msg("Error", "Account Number aur PIN dono bharo!", "error")
            return

        try:
            accno = int(accno)
            pin = int(pin)
        except ValueError:
            show_msg("Error", "Sirf numbers enter karo!", "error")
            return

        # Customer dhoondna — bank ke customers mein loop
        found = None
        for customer in bank.customers:
            if customer.account_object.account_number == accno:
                if customer.account_object.verify_pin(pin):  # PIN verify karo
                    found = customer
                    break

        if found:
            # Check karo account blocked hai ya nahi
            if found.account_object.status == "Blocked":
                show_msg(
                    "Error", "Aapka account block hai! Admin se rabta karein.", "error")
                return
            win.destroy()          # Login window band karo
            open_user_menu(found)  # User menu kholo
        else:
            show_msg("Error", "Galat Account Number ya PIN!", "error")

    tk.Frame(inner, bg=CARD, height=10).pack()
    tk.Button(inner, text="🔓  LOGIN", font=F_BTN, bg=GOLD, fg=BG,
              relief="flat", cursor="hand2", pady=10, command=login,
              activebackground=GOLD_H, activeforeground=BG).pack(fill="x", pady=(10, 0))


# ============================================================
# 3. USER MENU WINDOW
# ============================================================

def open_user_menu(customer):
    """User ka main menu — login k baad yahan aayega"""
    win = make_window("User Menu", 460, 560)
    make_header(win, "🏦", f"WELCOME, {customer.name.upper()}",
                f"Account: {customer.account_object.account_number}")

    card = tk.Frame(win, bg=CARD)
    card.pack(padx=30, pady=20, fill="x")
    inner = tk.Frame(card, bg=CARD)
    inner.pack(padx=20, pady=20, fill="x")

    # ---- Deposit ----
    def do_deposit():
        """Deposit window — paisa jama karna"""
        dwin = make_window("Deposit", 380, 400)
        make_header(dwin, "💰", "DEPOSIT", "Add money to account")
        df = tk.Frame(dwin, bg=CARD)
        df.pack(padx=30, pady=20, fill="x")
        di = tk.Frame(df, bg=CARD)
        di.pack(padx=15, pady=15, fill="x")
        e_amt = make_input(di, "Amount (Rs.)")

        def confirm_deposit():
            try:
                amt = float(e_amt.get().strip())
                if amt <= 0:
                    raise ValueError
            except ValueError:
                show_msg("Error", "Sahi amount enter karo!", "error")
                return
            if customer.account_object.deposit(amt):
                show_msg(
                    "Success", f"Rs. {amt} jama ho gaye!\nNew Balance: Rs. {customer.account_object.balance}")
                dwin.destroy()

        tk.Button(di, text="✔  DEPOSIT", font=F_BTN, bg=GREEN, fg=BG,
                  relief="flat", cursor="hand2", pady=10, command=confirm_deposit).pack(fill="x", pady=(15, 0))

    # ---- Withdraw ----
    def do_withdraw():
        """Withdraw window — paisa nikalna"""
        wwin = make_window("Withdraw", 380, 400)
        make_header(wwin, "💸", "WITHDRAW", "Take money from account")
        wf = tk.Frame(wwin, bg=CARD)
        wf.pack(padx=30, pady=20, fill="x")
        wi = tk.Frame(wf, bg=CARD)
        wi.pack(padx=15, pady=15, fill="x")
        e_amt = make_input(wi, "Amount (Rs.)")

        def confirm_withdraw():
            try:
                amt = float(e_amt.get().strip())
                if amt <= 0:
                    raise ValueError
            except ValueError:
                show_msg("Error", "Sahi amount enter karo!", "error")
                return
            if customer.account_object.withdraw(amt):
                show_msg(
                    "Success", f"Rs. {amt} nikal liye!\nNew Balance: Rs. {customer.account_object.balance}")
                wwin.destroy()
            else:
                show_msg(
                    "Error", f"Insufficient Balance!\nAvailable: Rs. {customer.account_object.balance}", "error")

        tk.Button(wi, text="✔  WITHDRAW", font=F_BTN, bg=RED, fg="white",
                  relief="flat", cursor="hand2", pady=10, command=confirm_withdraw).pack(fill="x", pady=(15, 0))

    # ---- Transfer ----
    def do_transfer():
        """Transfer window — kisi aur account mein paisa bhejna"""
        twin = make_window("Transfer", 380, 500)
        make_header(twin, "🔄", "TRANSFER", "Send money to another account")
        tf = tk.Frame(twin, bg=CARD)
        tf.pack(padx=30, pady=20, fill="x")
        ti = tk.Frame(tf, bg=CARD)
        ti.pack(padx=15, pady=15, fill="x")
        e_recv = make_input(ti, "Receiver Account Number")
        e_amt = make_input(ti, "Amount (Rs.)")

        def confirm_transfer():
            try:
                recv_no = int(e_recv.get().strip())
                amt = float(e_amt.get().strip())
                if amt <= 0:
                    raise ValueError
            except ValueError:
                show_msg("Error", "Sahi details enter karo!", "error")
                return

            # Receiver account dhoondna
            recv_acc = bank.search_account(recv_no)
            if not recv_acc:
                show_msg("Error", "Receiver account nahi mila!", "error")
                return
            if recv_no == customer.account_object.account_number:
                show_msg(
                    "Error", "Apne hi account mein transfer nahi kar sakte!", "error")
                return

            if customer.account_object.transfer(recv_acc, amt):
                show_msg(
                    "Success", f"Rs. {amt} transfer ho gaye Account {recv_no} mein!\nAapka Balance: Rs. {customer.account_object.balance}")
                twin.destroy()
            else:
                show_msg(
                    "Error", f"Insufficient Balance!\nAvailable: Rs. {customer.account_object.balance}", "error")

        tk.Button(ti, text="✔  TRANSFER", font=F_BTN, bg=GOLD, fg=BG,
                  relief="flat", cursor="hand2", pady=10, command=confirm_transfer).pack(fill="x", pady=(15, 0))

    # ---- Check Balance ----
    def do_balance():
        """Balance popup dikhao"""
        bal = customer.account_object.check_balance()
        show_msg(
            "Balance", f"Account: {customer.account_object.account_number}\n\nCurrent Balance: Rs. {bal}")

    # ---- Transactions ----
    def do_transactions():
        """Transaction history window"""
        twin = make_window("Transaction History", 460, 550)
        make_header(twin, "📜", "TRANSACTIONS",
                    f"Account: {customer.account_object.account_number}")

        # Scrollable text area — zyada transactions honge to scroll kar sako
        frame = tk.Frame(twin, bg=CARD)
        frame.pack(padx=30, pady=20, fill="both", expand=True)

        # Scrollbar aur Text widget saath mein
        scrollbar = tk.Scrollbar(frame)                    # Scrollbar widget
        # Right side pe lagao
        scrollbar.pack(side="right", fill="y")

        txt = tk.Text(frame, font=("Courier", 10), bg=INPUT_BG, fg=TEXT,
                      relief="flat", bd=10,
                      yscrollcommand=scrollbar.set)        # Scrollbar se connect karo
        txt.pack(fill="both", expand=True)
        # Text ko scroll karo
        scrollbar.config(command=txt.yview)

        txns = customer.account_object.show_transactions()
        if not txns:
            txt.insert("end", "Koi transaction nahi mila.")
        else:
            for i, t in enumerate(txns, 1):
                # "end" = text k aakhir mein add karo
                txt.insert("end", f"{i}. {t}\n")

        txt.config(state="disabled")   # Read-only — user edit na kar sake

    # ---- Logout ----
    def logout():
        win.destroy()  # User menu band karo — main menu wapas aayega

    # Buttons banana
    make_btn(inner, "Deposit",             "💰", do_deposit,     color=GREEN)
    make_btn(inner, "Withdraw",            "💸", do_withdraw,    color=RED)
    make_btn(inner, "Transfer",            "🔄", do_transfer)
    make_btn(inner, "Check Balance",       "💳", do_balance)
    make_btn(inner, "Transaction History", "📜", do_transactions)
    make_btn(inner, "Logout",              "🚪", logout,         color=MUTED)


# ============================================================
# 4. ADMIN LOGIN WINDOW
# ============================================================

def open_admin_login():
    """Admin Login window"""
    win = make_window("Admin Login", 420, 750)
    make_header(win, "🔐", "ADMIN LOGIN", "Authorized personnel only")

    card = tk.Frame(win, bg=CARD)
    card.pack(padx=30, pady=20, fill="both", expand=True)
    inner = tk.Frame(card, bg=CARD)
    inner.pack(padx=20, pady=20, fill="both", expand=True)

    e_user = make_input(inner, "Username")
    e_pass = make_input(inner, "Password")
    e_pass.config(show="●")   # Password hide karo

    def login():
        uname = e_user.get().strip()
        pwd = e_pass.get().strip()

        # Admin credentials verify karo
        if uname == admin.username and pwd == admin.password:
            win.destroy()
            open_admin_menu()     # Admin menu kholo
        else:
            show_msg("Error", "Galat Username ya Password!", "error")

    tk.Frame(inner, bg=CARD, height=10).pack()
    tk.Button(inner, text="🔓  ADMIN LOGIN", font=F_BTN, bg=GOLD, fg=BG,
              relief="flat", cursor="hand2", pady=10, command=login,
              activebackground=GOLD_H, activeforeground=BG).pack(fill="x", pady=(10, 0))


# ============================================================
# 5. ADMIN MENU WINDOW
# ============================================================

def open_admin_menu():
    """Admin ka control panel"""
    win = make_window("Admin Panel", 460, 580)
    make_header(win, "⚙️", "ADMIN PANEL", "Bank Control Center")

    card = tk.Frame(win, bg=CARD)
    card.pack(padx=30, pady=20, fill="x")
    inner = tk.Frame(card, bg=CARD)
    inner.pack(padx=20, pady=20, fill="x")

    # ---- View All Accounts ----
    def view_accounts():
        """Saare accounts dikhao"""
        vwin = make_window("All Accounts", 500, 500)
        make_header(vwin, "📋", "ALL ACCOUNTS", f"Total: {len(bank.accounts)}")

        frame = tk.Frame(vwin, bg=CARD)
        frame.pack(padx=30, pady=20, fill="both", expand=True)
        scrollbar = tk.Scrollbar(frame)
        scrollbar.pack(side="right", fill="y")
        txt = tk.Text(frame, font=("Courier", 10), bg=INPUT_BG, fg=TEXT,
                      relief="flat", bd=10, yscrollcommand=scrollbar.set)
        txt.pack(fill="both", expand=True)
        scrollbar.config(command=txt.yview)

        if not bank.accounts:
            txt.insert("end", "Koi account nahi hai abhi.")
        else:
            for acc in bank.accounts:
                txt.insert("end", f"{'='*35}\n")
                txt.insert("end", f"Account No : {acc.account_number}\n")
                txt.insert("end", f"Balance    : Rs. {acc.balance}\n")
                txt.insert("end", f"Type       : {acc.account_type}\n")
                txt.insert("end", f"Status     : {acc.status}\n")
                if hasattr(acc, "customer"):
                    txt.insert("end", f"Customer   : {acc.customer.name}\n")
                txt.insert("end", "\n")
        txt.config(state="disabled")

    # ---- View All Customers ----
    def view_customers():
        """Saare customers dikhao"""
        cwin = make_window("All Customers", 500, 500)
        make_header(cwin, "👥", "ALL CUSTOMERS",
                    f"Total: {len(bank.customers)}")

        frame = tk.Frame(cwin, bg=CARD)
        frame.pack(padx=30, pady=20, fill="both", expand=True)
        scrollbar = tk.Scrollbar(frame)
        scrollbar.pack(side="right", fill="y")
        txt = tk.Text(frame, font=("Courier", 10), bg=INPUT_BG, fg=TEXT,
                      relief="flat", bd=10, yscrollcommand=scrollbar.set)
        txt.pack(fill="both", expand=True)
        scrollbar.config(command=txt.yview)

        if not bank.customers:
            txt.insert("end", "Koi customer nahi hai abhi.")
        else:
            for c in bank.customers:
                txt.insert("end", f"{'='*35}\n")
                txt.insert("end", f"Name       : {c.name}\n")
                txt.insert("end", f"Phone      : {c.phone_number}\n")
                txt.insert("end", f"CNIC       : {c.cnic}\n")
                txt.insert(
                    "end", f"Account No : {c.account_object.account_number}\n")
                txt.insert(
                    "end", f"Balance    : Rs. {c.account_object.balance}\n")
                txt.insert(
                    "end", f"Status     : {c.account_object.status}\n\n")
        txt.config(state="disabled")

    # ---- View All Transactions ----
    def view_transactions():
        """Sab accounts ki transactions dikhao"""
        twin = make_window("All Transactions", 500, 500)
        make_header(twin, "📜", "ALL TRANSACTIONS", "Complete bank history")

        frame = tk.Frame(twin, bg=CARD)
        frame.pack(padx=30, pady=20, fill="both", expand=True)
        scrollbar = tk.Scrollbar(frame)
        scrollbar.pack(side="right", fill="y")
        txt = tk.Text(frame, font=("Courier", 10), bg=INPUT_BG, fg=TEXT,
                      relief="flat", bd=10, yscrollcommand=scrollbar.set)
        txt.pack(fill="both", expand=True)
        scrollbar.config(command=txt.yview)

        if not bank.accounts:
            txt.insert("end", "Koi account nahi hai.")
        else:
            for acc in bank.accounts:
                txt.insert("end", f"\nAccount: {acc.account_number}\n")
                txt.insert("end", f"{'-'*30}\n")
                if acc.transactions:
                    for t in acc.transactions:
                        txt.insert("end", f"  • {t}\n")
                else:
                    txt.insert("end", "  Koi transaction nahi.\n")
        txt.config(state="disabled")

    # ---- Block Account ----
    def block_account():
        """Account block karo"""
        bwin = make_window("Block Account", 380, 500)
        make_header(bwin, "🚫", "BLOCK ACCOUNT", "Restrict account access")
        bf = tk.Frame(bwin, bg=CARD)
        bf.pack(padx=30, pady=20, fill="x")
        bi = tk.Frame(bf, bg=CARD)
        bi.pack(padx=15, pady=15, fill="x")
        e_acc = make_input(bi, "Account Number to Block")

        def confirm_block():
            try:
                accno = int(e_acc.get().strip())
            except ValueError:

                show_msg("Error", "Sahi account number do!", "error")
                return
            if admin.block_account(bank, accno):
                show_msg("Success", f"Account {accno} block ho gaya!")
                bwin.destroy()
            else:
                show_msg("Error", "Account nahi mila!", "error")

        tk.Button(bi, text="🚫  BLOCK", font=F_BTN, bg=RED, fg="white",
                  relief="flat", cursor="hand2", pady=10, command=confirm_block).pack(fill="x", pady=(15, 0))

    # ---- Unblock Account ----
    def unblock_account():
        """Account unblock karo"""
        uwin = make_window("Unblock Account", 380, 500)
        make_header(uwin, "✅", "UNBLOCK ACCOUNT", "Restore account access")
        uf = tk.Frame(uwin, bg=CARD)
        uf.pack(padx=30, pady=20, fill="x")
        ui = tk.Frame(uf, bg=CARD)
        ui.pack(padx=15, pady=15, fill="x")
        e_acc = make_input(ui, "Account Number to Unblock")

        def confirm_unblock():
            try:
                accno = int(e_acc.get().strip())
            except ValueError:
                show_msg("Error", "Sahi account number do!", "error")
                return
            if admin.unblock_account(bank, accno):
                show_msg("Success", f"Account {accno} active ho gaya!")
                uwin.destroy()
            else:
                show_msg("Error", "Account nahi mila!", "error")

        tk.Button(ui, text="✅  UNBLOCK", font=F_BTN, bg=GREEN, fg=BG,
                  relief="flat", cursor="hand2", pady=10, command=confirm_unblock).pack(fill="x", pady=(15, 0))

    # ---- Bank Summary ----
    def bank_summary():
        """Bank ki summary popup"""
        total = bank.total_bank_balance()
        active = sum(1 for a in bank.accounts if a.status == "Active")
        blocked = sum(1 for a in bank.accounts if a.status == "Blocked")
        msg = (f"Bank Name     : {bank.bank_name}\n\n"
               f"Total Accounts  : {len(bank.accounts)}\n"
               f"Total Customers : {len(bank.customers)}\n"
               f"Active Accounts : {active}\n"
               f"Blocked Accounts: {blocked}\n\n"
               f"Total Balance   : Rs. {total}")
        show_msg("Bank Summary", msg)

    # ---- Logout ----
    def logout():
        win.destroy()

    # Buttons
    make_btn(inner, "View All Accounts",    "📋", view_accounts)
    make_btn(inner, "View All Customers",   "👥", view_customers)
    make_btn(inner, "View All Transactions", "📜", view_transactions)
    make_btn(inner, "Block Account",        "🚫", block_account,   color=RED)
    make_btn(inner, "Unblock Account",      "✅", unblock_account, color=GREEN)
    make_btn(inner, "Bank Summary",         "📊", bank_summary,    color=GOLD)
    make_btn(inner, "Logout",               "🚪", logout,          color=MUTED)


# ============================================================
# MAIN MENU — Ye pehli window hai jo khulegi
# Sirf yahi file run karo — sab yahan se connected hai
# ============================================================

def build_main_menu():
    """Main window banana — yahan se sab shuru hota hai"""

    # ---- Main Window ----
    root = tk.Tk()                          # Tk() = sabse pehli aur main window
    root.title("Smart Bank Management System")
    root.geometry("480x620")
    root.resizable(False, False)
    root.configure(bg=BG)

    # Screen ke center mein lagao
    root.update_idletasks()
    x = (root.winfo_screenwidth() // 2) - 240
    y = (root.winfo_screenheight() // 2) - 310
    root.geometry(f"480x620+{x}+{y}")

    # ---- Header ----
    header = tk.Frame(root, bg=BG)
    header.pack(pady=(35, 0), padx=40, fill="x")

    # Gold top line
    c1 = tk.Canvas(header, height=2, bg=BG, highlightthickness=0)
    c1.pack(fill="x")
    c1.create_line(0, 1, 480, 1, fill=GOLD, width=1)

    tk.Label(header, text="🏛", font=("Segoe UI Emoji", 36),
             bg=BG, fg=GOLD).pack(pady=(18, 4))
    tk.Label(header, text="STATE BANK", font=F_TITLE, bg=BG, fg=GOLD).pack()
    tk.Label(header, text="Management System", font=F_SUB,
             bg=BG, fg=MUTED).pack(pady=(2, 0))

    # Online status
    sf = tk.Frame(header, bg=BG)
    sf.pack(pady=(8, 0))
    tk.Label(sf, text="●", font=("Arial", 8), bg=BG,
             fg=GREEN).pack(side="left", padx=(0, 4))
    tk.Label(sf, text="SYSTEM ONLINE", font=(
        "Courier", 8), bg=BG, fg=GREEN).pack(side="left")

    # Gold bottom line
    c2 = tk.Canvas(header, height=2, bg=BG, highlightthickness=0)
    c2.pack(fill="x", pady=(14, 0))
    c2.create_line(0, 1, 480, 1, fill=GOLD, width=1)

    # ---- Card with Buttons ----
    card = tk.Frame(root, bg=CARD)
    card.pack(padx=40, pady=28, fill="x")
    inner = tk.Frame(card, bg=CARD)
    inner.pack(padx=25, pady=28, fill="x")

    tk.Label(inner, text="— MAIN MENU —", font=("Courier", 10),
             bg=CARD, fg=MUTED).pack(pady=(0, 18))

    # Exit function — confirm karke band karo
    def exit_app():
        if messagebox.askyesno("Exit", "Kya aap exit karna chahte hain?"):
            root.destroy()   # destroy() = window + program band

    # Main menu buttons — har button ek window kholta hai
    make_btn(inner, "Create Account", "📋", open_create_account)
    make_btn(inner, "User Login",     "👤", open_user_login)
    make_btn(inner, "Admin Login",    "🔐", open_admin_login)
    make_btn(inner, "Exit",           "✖",  exit_app, color=RED)

    # ---- Footer ----
    footer = tk.Frame(root, bg=BG)
    footer.pack(side="bottom", pady=14)
    tk.Label(footer, text="v1.0.0  |  Developed by Ali Rind Baloch",
             font=F_SMALL, bg=BG, fg=MUTED).pack()
    tk.Label(footer, text="© 2025 State Bank Management System",
             font=F_SMALL, bg=BG, fg="#374151").pack(pady=(2, 0))

    root.mainloop()   # Program tab tak chale jab tak window band na ho


# ============================================================
# PROGRAM SHURU KARO — Sirf is file ko run karo
# ============================================================
build_main_menu()
