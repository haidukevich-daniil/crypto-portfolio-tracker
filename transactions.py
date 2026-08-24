from storage import save_portfolio
from datetime import datetime

def confirm_action(portfolio, new_id, operation, coin_name, coin_price, coin_quantity):
    while True:
        confirm = input("Are you sure? (y/n) ").lower()

        if confirm == "y":
            portfolio.append({"id": new_id,
                "operation": operation,
                "name": coin_name, 
                "price": coin_price, 
                "quantity": coin_quantity,
                "time": datetime.now().strftime("%d-%m-%Y %H:%M")
                })
            save_portfolio(portfolio)
            return True
        
        elif confirm == "n":
            return False
        
        else:
            print("Enter y or n")


def float_check(prompt):
    while True:
        try:
            value = float(input(prompt))

            if value > 0:
                return value
            else:
                print("Must be greater than 0")

        except ValueError:
            print("Please enter a valid number")


def get_amount(portfolio, coin_name):
    amount = 0

    for coin in portfolio:
        if coin["name"] == coin_name:
            if coin["operation"] == "BUY":
                amount += coin["quantity"]
            else:
                amount -= coin["quantity"]

    return amount


def buy_or_sell(portfolio):
    print("\nChoose the operation")  

    while True:
        coin_operation = input("Buy or sell: ").upper()
        match coin_operation:
            case "BUY":
                buy_coin(portfolio)
                break

            case "SELL":
                sell_coin(portfolio)
                break

            case _:
                print("Invalid operation\n")


def buy_coin(portfolio):
    print("\nBuying")
    new_id = max((coin['id'] for coin in portfolio), default=0) + 1

    while True:
        coin_name = input("Enter coin name: ").upper()
        coin_price = float_check("Enter coin price: ")
        coin_quantity = float_check("Enter quantity: ")

        if confirm_action(portfolio, new_id, "BUY", coin_name, coin_price, coin_quantity):
            return


def sell_coin(portfolio):
    print("\nSelling")

    new_id = max((coin['id'] for coin in portfolio), default=0) + 1

    while True:
        coin_name = input("Enter coin name: ").upper()
        coin_price = float_check("Enter coin price: ")
        coin_quantity = float_check("Enter quantity: ")

        current_amount = get_amount(portfolio, coin_name)

        if coin_quantity > current_amount:
            print("Not enough coins")
            print(f"{coin_name}: {current_amount}")
        else:
            if confirm_action(portfolio, new_id, "SELL", coin_name, coin_price, coin_quantity):
                return


def delete_transaction(portfolio):
    print("\nDeleting")

    operation_id = float_check("Enter transaction ID to delete: ")

    for coin in portfolio:
        if coin['id'] == operation_id:
            portfolio.remove(coin)
            save_portfolio(portfolio)
            print("Transaction deleted")
            return 

    print("Transaction not found")