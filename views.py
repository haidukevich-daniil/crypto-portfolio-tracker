from api import get_current_price

def view_transactions(portfolio):
    if not portfolio:
        print("Portfolio is empty\n")
        return
    
    print("\n=== Transactions ===")

    print(
        f"{'ID':<4}"
        f"{'Operation':<11}"
        f"{'Coin':<8}"
        f"{'Price':<10}"
        f"{'Quantity':<12}"
        f"{'Value':<12}"
        f"Time"
    )

    for coin in portfolio:
        print(
            f"{coin['id']:<4}"
            f"{coin['operation']:<11}"
            f"{coin['name']:<8}"
            f"${coin['price']:<9g}"
            f"{coin['quantity']:<12g}"
            f"${coin['price'] * coin['quantity']:<11g}"
            f"{coin['time']}"
        )


def view_balance(portfolio):
    if not portfolio:
        print("Portfolio is empty\n")
        return

    print("\n=== Balance ===")
    print(
        f"{'Coin':<8}"
        f"{'Quantity':<12}"
        f"{'Price':<10}"
        f"{'Value':<12}"
    )

    balance = {}

    for coin in portfolio:

        name = coin['name']

        if name not in balance:
            balance[name] = 0

        if coin["operation"] == "BUY":
            balance[name] += coin["quantity"]
        else:
            balance[name] -= coin["quantity"]

    for name, quantity in balance.items():
        if quantity > 0:
            current_price = get_current_price(name)
            value = quantity * current_price

            print(
                    f"{name:<8}"
                    f"{quantity:<11g}"
                    f"${current_price:<10g}"
                    f"${value:<11.2f}"
                )
