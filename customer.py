from account import Account


class Customer:

    def __init__(self, name, phone_number, cnic, account_object):
        self.name = name
        self.phone_number = phone_number
        self.cnic = cnic
        self.account_object = account_object

        # show customer info method
    def show_customer_info(self):

        print("\n===== CUSTOMER INFO ===")
        print(f"Name : {self.name}")
        print(f"Phone: {self.phone_number}")
        print(f"CNIC : {self.cnic}")

        # Account object ka data access
        print(f"Account number : {self.account_object.account_number}")
        print(f"Balance :{self.account_object.balance}")
        print(f"Account Type : {self.account_object.account_type}")
        print(f"Status : {self.account_object.status}")

        # UPDATE PHONE NUMBER METHOD
    def update_phone_number(self, new_number):
        # replacing old number
        self.phone_number = new_number
        print("phone number updated successfully")


if __name__ == "__main__":

    acc1 = Account(1001, 50000, 1234, "Savings", "Active")

    customer1 = Customer("Ali Rind", "03052069475", "43101-7601742-1", acc1)

    # Method calling
    # customer info show method

    customer1.show_customer_info()

    # UPDATE PHONE NUMBER
    customer1.update_phone_number(3425268096)

    print("\nUpdated phone number")
    print(customer1.phone_number)

    # ACCOUNT METHOD ACCESS KRNA

    # DEPOSIT METHOD
    customer1.account_object.deposit(5000)

    # WITHDRAW METHOD
    customer1.account_object.withdraw(3000)

    # check balance method
    customer1.account_object.check_balance()

    # show transactions
    customer1.account_object.show_transactions()

    # verify pin

    entered_pin = 1234

    if customer1.account_object.verify_pin(entered_pin):
        print("\nLogin successfull")

    else:
        print("\nWrong pin")
