from storage import load_portfolio
from transactions import buy_or_sell, delete_transaction
from views import  view_transactions, view_balance
from pnl import view_pnl


portfolio = load_portfolio()

while True:

    print("\n=== Crypto Portfolio ===")
    print("1. Make transaction")
    print("2. View transactions")
    print("3. View balance")
    print("4. View trades")
    print("5. Delete transaction")
    print("0. Exit")


    option = input("Select an option: ")

    match option:

        case "1":
            buy_or_sell(portfolio)

        case "2":
            view_transactions(portfolio)

        case "3":
            view_balance(portfolio)

        case "4":
            view_pnl(portfolio)

        case "5":
            delete_transaction(portfolio)

        case "0":
            print("Exit\n")
            break

        case _:
            print("Invalid option\n")
            