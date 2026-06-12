from bank import Bank
from customer import Customer
from account import Account

# Admin Class me ye sab import kiyai q k wo in sabka access lega


class Admin:

    # Constructer for initializing objects

    def __init__(self, username, password):
        self.username = username
        self.password = password
    # VIEW ALL ACCOUNTS METHOD :

    def view_all_accounts(self, bank):
        print("\n===== All Accounts =====")

        # BANK KI ACCOUNTS LIST PER LOOP CHLEGA
        for account in bank.accounts:
            print(f"Account Number:{account.account_number}")
            print(f"Balance :{account.balance}")
            print(f"Account Type: {account.account_type}")
            print(f"Status :{account.status}")

            # AGAR ACCOUNT ME CUSTOMER REFERENCE HAI
            if hasattr(account, "customer"):
                print(f"Customer Name: {account.customer.name}")

                print("----------------")

    # VIEW ALL CUSTOMER METHOD
    def view_all_users(self, bank):
        print("\nALL USERS ====")

        # UNIQUE CUSTOMER COLLECT KRNE K LIYAI SET USE HOGA
        customers_seen = set()

        for account in bank.accounts:
            if hasattr(account, "customer"):
                customer = account.customer
                if customer not in customers_seen:
                    customers_seen.add(customer)
                    print(f"Customer Name: {customer.name}")
                    if hasattr(customer, "age"):
                        print(f"Age :{customer.age}")
                    if hasattr(customer, "address"):
                        print(f"Address :{customer.address}")
                    print(f"Phone :{customer.phone_number}")
                    print(f" Account :{account.account_number}")

                    print("---------------------")
    # BLOCK ACCOUNT METHOD

    def block_account(self, bank, account_number):
        # ACCOUNT SEARCH KRO
        account = bank.search_account(account_number)
        if account:
            account.status = "Blocked"
            print(f"Account Number: {account_number} Blocked Sucessfully")
        else:
            print("Account Not Found")

    # UNBLOCK METHOD FOR ADMIN
    def unblock_account(self, bank, account_number):
        # Account search
        account = bank.search_account(account_number)

        if account:
            account.status = "Active"
            print(f"Account Number: {account_number} Active Successfully")
        else:
            print("Account Not  Found")

    # View all transactions
    def view_all_transactions(self, bank):
        print("\n======All transactions===")

        for account in bank.accounts:
            print(f"\nAccount Number:{account.account_number}")
            # Agar transaction list hai to
            if hasattr(account, "transactions") and account.transactions:
                for transaction in account.transactions:
                    print(f" {transaction}")
            else:
                print("No transactions found")

                print("---------------------")

    # VIEW BANK SUMMARY
    def view_bank_summary(self, bank):
        print("\n==== BANK SUMMARY ====")
        print(f"Bank Name{bank.bank_name}")
        print(f"Total Accounts: {len(bank.accounts)}")

        # Active aur blocked account count krege
        active = sum(1 for acc in bank.accounts if acc.status == "Active")
        blocked = sum(1 for acc in bank.accounts if acc.status == "Blocked")

        print(f"Active Accounts: {active}")
        print(f"Blocked Accounts:{blocked}")

        # Total balance
        total_balance = bank.total_bank_balance()
        print("================")

# ALL METHOD OF BANK CLASS WILL BE CALLED


# BANK BNAYE
if __name__ == "__main__":

    my_bank = Bank("State Bank")
    admin = Admin("admin123", "password123")

# bank me kuch account add krna wrna error ayega bank empty ayega
    acc1 = Account(1001, 50000, 1234, "Savings", "Active")
    # Customer attatch
    customer1 = Customer("Ali Rind", "03052069475", "4310176017421", acc1)
    acc1.customer = customer1
    my_bank.create_account(acc1)

    # ab admin k sab method call honge
    admin.view_all_accounts(my_bank)

    # view all user method
    admin.view_all_users(my_bank)

    # block account method
    admin.block_account(my_bank, 1001)

    # unblock account method
    admin.unblock_account(my_bank, 1001)

    # view all transactions method
    admin.view_all_transactions(my_bank)

    # view bank summary method
    admin.view_bank_summary(my_bank)
