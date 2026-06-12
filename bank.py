class Bank:
    def __init__(self, bank_name):
        self.bank_name = bank_name

        # customer list add for adding customer in bank
        self.customers = []

        # make a list to store all accounts
        self.accounts = []

        # ADD ACCOUNT METHOD
    def create_account(self, account_object):
        # naye list me account add hoga
        self.accounts.append(account_object)
        print("Account created successfully")

        # SHOW ALL ACCOUNTS METHOD
    def show_all_accounts(self):
        print("\n==== ALL BANK ACCOUNTS ====")

        # HAR ACCOUNT KO LOOP SE PRINT KREGE
        for acc in self.accounts:
            print(f"Account number : {acc.account_number}")
            print(f"Balance : {acc.balance}")
            print(f"Type : {acc.account_type}")
            print(f"Status : {acc.status}")

            # SEARCH ACCOUNT METHOD
    def search_account(self, account_number):
        # ab hum for loop use krege wo har account check krega
        for acc in self.accounts:

            # ab matching k liyai condition
            if acc.account_number == account_number:
                print("\nAccound found")
                print(f"Account Number : {acc.account_number}")
                print(f"Balance : {acc.balance}")
                print(f"Type : {acc.account_type}")
                print(f"status : {acc.status}")
                return acc
            # Agar account na mile

        else:
            print("Account not found")
            return None

            # DELETE ACCOUNT METHOD

    def delete_account(self, account_number):
        # Har account check k wo exist krta hai ya nhin
        for acc in self.accounts:
            if acc.account_number == account_number:

                # ACCOUNT REMOVE HOJAYEGA LIST SE
                self.accounts.remove(acc)
                print("Account Deleted Sucessfully")
                return
            print("Account Not Found")

    # TOTAL BALANCE CHECK METHOD
    def total_bank_balance(self):
        total = 0

        # Sab account ka balance add hoga
        for acc in self.accounts:
            total += acc.balance

        print(f"\nTotal Bank Balance: {total}")
        return total
