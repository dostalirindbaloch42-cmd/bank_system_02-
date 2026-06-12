class Account:

    def __init__(self, account_number, balance, pin, account_type, status):

        self.account_number = account_number
        self.balance = balance
        self.pin = pin
        self.account_type = account_type
        self.status = status

        # Empty List for Transaction history
        self.transactions = []

        if balance > 0:
            self.transactions.append(f"Account opened with: {balance}")

        # Deposit Method

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount

            # Transaction history save k liyai

            self.transactions.append(
                f"Deposited {amount} | Balance:{self.balance}")

            print(f"{amount} deposited successfully.New Balance:{self.balance}")

        else:
            print("Invalid amount")

        # Withdraw Method

    def withdraw(self, amount):
        # to check balance is enough or not

        if amount <= self.balance:
            self.balance -= amount

            # Transaction save
            self.transactions.append(
                f"withdraw {amount} | Balance:{self.balance}")

            print(f"{amount} withdrawn successfully.New Balance:{self.balance}")
            return True
        else:
            print(f"Insufficient successfully!Availaible: {self.balance}")
            return False

        # TRANSFER METHOD

    def transfer(self, receiver_account, amount):
        # check balance is enough or not

        if amount <= self.balance:

            # sender balance kam hoga
            self.balance -= amount

            # receiver balance increase
            receiver_account.balance += amount

            # sender history
            self.transactions.append(f"Transfered {amount} to account"
                                     f"{receiver_account.account_number} | Balance:{self.balance}")

        # Receiver history

            receiver_account.transactions.append(
                f"Received {amount} from account{self.account_number} | Balance:{receiver_account.balance}")

            print(
                f"Transfer Successful! {amount} transfered to account{receiver_account.account_number}")
        else:
            print(f"Insufficiant balance! Availaible:{self.balance}")

            # check balance method show that balance after transfer
    def check_balance(self):
        print(f"Current balance = {self.balance}")
        return self.balance

        # verify pin method for user

    def verify_pin(self, entered_pin):

        # entered pin original pin se compare hoga
        if self.pin == entered_pin:
            return True
        else:
            return False

        # show transactions customer ka transaction history show krne k liyai
    def show_transactions(self):
        print("\nTransaction History")

        if not self.transactions:
            print("No transaction yet")
        else:

            # loop lgega list par jese k history ko readeable form me new line p print kre

            for transactions in self.transactions:
                print(transactions)

        print("=" * 30)
