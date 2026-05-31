# bank accounts

accounts = {
    "A001": {"name": "Ramesh Thapa", "balance": 15000, "pin": "1234"},
    "A002": {"name": "Sunita Karki", "balance": 8500, "pin": "5678"},
    "A003": {"name": "Bikash Rai", "balance": 22000, "pin": "9012"}
}

def atm(account_id, pin, action, amount=0):

    # check if account exists
    if account_id not in accounts:
        print("Account not found")
        return

    # check pin
    if pin != accounts[account_id]["pin"]:
        print("Incorrect PIN")
        return

    # check balance
    if action == "balance":
        print("Name:", accounts[account_id]["name"])
        print("Balance:", accounts[account_id]["balance"])

    # deposit money
    elif action == "deposit":
        accounts[account_id]["balance"] += amount

        print("Deposit successful")
        print("New Balance:", accounts[account_id]["balance"])

    # withdraw money
    elif action == "withdraw":

        if amount > accounts[account_id]["balance"]:
            print("Insufficient funds")

        else:
            accounts[account_id]["balance"] -= amount

            print("Withdrawal successful")
            print("Remaining Balance:", accounts[account_id]["balance"])


# test cases

atm("A001", "1234", "balance")

atm("A002", "0000", "withdraw", 2000)

atm("A002", "5678", "deposit", 3000)

atm("A003", "9012", "withdraw", 25000)

atm("A004", "1111", "balance")