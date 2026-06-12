# Classes import krna

from bank import Bank
from customer import Customer
from account import Account
from admin import Admin

# OBJECT BNANA
# REAL SYSTEM KE OBJECTS CREATE KAR RHE HAIN

# BANK OBJECT FOR HANDLING DATA
bank = Bank("State Bank")

# ADMIN KA OBJECT JO SARA DATA HANDLE KREGA
admin = Admin("admin123", "password123")

# Main loop
# Program tab tak chlega jab tak user exit na kare
# ==============================================

while True:
    # ====================================
    # MAIN MENU DISPLAY
    # USER KO OPTION DIKHANA

    print("\n==== SMART BANK MANAGEMENT SYSTEM ======")
    print("1.Create Account")  # Naya account bnaye
    print("2.User Login")     # use ke tor par login krne k liyai
    print("3.Admin Login")    # Admin ke tor par login krne k liyai
    print("4.Exit")           # Progam band krne ke liyai

    choice = input("Enter Choice:")

    # =================================================
    # OPTION 1: CREATE ACCOUNT
    # NAYA ACCOUNT BNANE KA PROCESS
    # ======================================

    if choice == "1":
        print("\n====== CREATE ACCOUNT =====")
        # User se basic info lena
        name = input("Enter Name:")
        phone = input("Enter Phone Number:")
        cnic = input("Enter Cnic:")
        account_number = int(input("Enter Account Number:"))
        # INITIAL BALANCE: account kholte waqt jo minimum balance hota hai
        balance = float(input("Enter Starting Balance:"))
        pin = int(input("Create Pin:"))
        account_type = input("Enter Account Type:")  # Saving/Current/etc

        # Account object bnana
        # Account ki dettails store krne k liyai
        # ====================================
        acc = Account(account_number, balance, pin, account_type,
                      "Active")  # account is active

        # Customer object bnana
        # Customers ki detail aur account linked krne k liyai
        # ====================================================
        customer_obj = Customer(name, phone, cnic, acc)

        # ============================================
        # Bank k customer list me add krna
        # ============================================
        acc.customer = customer_obj
        bank.customers.append(customer_obj)
        bank.accounts.append(acc)
        print("Account Created Sucessfully")

        # ============================================
        # OPTION 2: USER LOGIN
        # EXISTING USER KA LOGIN PROCESS
        # =============================================

    elif choice == "2":
        print("\n====== USER LOGIN =====")

        # login credentials lena
        entered_account = int(input("Enter Account Number: "))
        entered_pin = int(input("Enter your Pin: "))

        found_customer = None  # customer find krne k liyai variable

        # CUSTOMER SEARCH
        # BANK K SARE CUSTOMERS MEIN DHOONDNA
        # ==================================
        for customer in bank.customers:
            # check krna account number match krta hai ya nhin
            if (customer.account_object.account_number == entered_account):

                # pir check krege k pin match krta hai ya nhin
                if customer.account_object.verify_pin(entered_pin):

                    found_customer = customer  # customer mil gya
                    break  # loop se bahir ajao

    # LOGIN SUCCESSFULL
    # AGAR CUSTOMER MIL GYA TO USER MENU DIKHAO
    # ======================================
        if found_customer:
            print("Login Sucessfull")
        # USER MENU LOOP
        # USER K ACTIONS KO HANDLE KRNE K LIYAI
        # ======================================
            while True:
                print("\n====== USER MENU =====")
                print("1. Deposit")
                print("2. Withdraw")
                print("3. Check Balance")
                print("4. Transactions")
                print("5. Logout ")
                user_choice = input("Enter Choice: ")

            # Deposit Option
            # Account me paisa jama krna
            # ============================================
                if user_choice == "1":
                    amount = float(input("Enter Ammount: "))
                    found_customer.account_object.deposit(amount)

            # Withdraw option dikhna
            # Account se paise nikalna
            # ===================================

                elif user_choice == "2":
                    amount = float(input("Enter Ammount: "))
                    found_customer.account_object.withdraw(amount)

            # Check Balance
            # Current Balance dikhna
                elif user_choice == "3":
                    found_customer.account_object.check_balance()

            # TRANSACTIONS OPTION
            # Transaction history dekhna
            # =======================================
                elif user_choice == "4":
                    found_customer.account_object.show_transactions()

            # LOGOUT OPTION
            # USER KO LOGOUT KRNA
            # ======================================
                elif user_choice == "5":
                    print("Logout Sucessfully")
                    break  # User Menu loop se bahar ana
            # ========================================
            # Invalid Choice Option
            # Agar user ne galat option select kiya
            # =======================================
                else:
                    print("Invalid Choice")
                # =====================================
        # LOGIN FAILED
        # AGAR ACCOUNT NUMBER YA PIN GALAT HAI
        else:

            print("Invalid Account Number or PIN")

    # OPTION 3: ADMIN LOGIN
    # ADMIN K LOGIN PROCESS
    # ====================================
    elif choice == "3":
        username = input("Enter username: ")
        password = input("Enter password: ")

        # ===========================================
        # ADMIN VERIFICATION
        # Check krna k user name aur password correct hai ya nhin
        # =======================================================
        if username == admin.username and password == admin.password:
            print("Admin login Sucessfull")

            # ADMIN MENU LOOP
            # ADMIN K ACTION KO HANDLE KRNE K LIYAI
            # =====================================================
            while True:
                print("\n====== ADMIN MENU ========")
                print("1. View All Users")
                print("2. View transactions")
                print("3. Logout")

                admin_choice = input("Enter Choice: ")

                # VIEW ALL USERS
                # Sare Customer ki list dekhna
                # =============================
                if admin_choice == "1":
                    admin.view_all_users(bank)

                # VIEW ALL TRANSACTIONS
                # SARE TRANSACTION KI LIST DEKHNA
                # ====================================
                elif admin_choice == "2":
                    admin.view_all_transactions(bank)

                # Admin logout
                # Admin ko logout krna
                # ================================
                elif admin_choice == "3":
                    print("Admin Logged Out")
                    break

                else:
                    print("Invalid Choice")

            # INVALID ADMIN CREDENTIALS
            # AGAR ADMIN KA USERNAME YA PASSWORD GALAT HAI
            # ============================================
        else:
            print("Wrong Admin Credentials")

     # OPTION 4: EXIT
     # Program ko band krna
     # =========================================

    elif choice == "4":
        print("\n" + "="*50)
        print("        THANK YOU FOR USING OUR BANK")
        print("\n" + "="*50)
        print("  Developed by: Ali Rind Baloch ")
        print("="*50)
        print("\n")
        print("Thank You")
        break

    # INVALID MENU CHOICE
    # AGAR USER NE 1-4 K ILAWA KOI OPTION DIYA
    # ======================================
    else:
        print("Invalid Choice")
