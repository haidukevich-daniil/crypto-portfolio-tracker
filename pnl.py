
def count_buy_or_sell(portfolio):
    buy_count = 0
    sell_count = 0
    invest = 0

    for coin in portfolio:
        if coin['operation'] == "BUY":
            buy_count += 1
            invest += coin['price'] * coin['quantity']
        else:
            sell_count += 1

    return buy_count, sell_count, invest


def get_statistics(portfolio):
    buy_count, sell_count, invest = count_buy_or_sell(portfolio)

    print("\n=== Statistics ===")
    print(f"Total transactions: {buy_count + sell_count}")
    print(f"Buys: {buy_count}")
    print(f"Sells: {sell_count}")
    print(f"Total invested: ${invest}")


def calculate_pnl(portfolio):
    holdings = {}
    trades = []

    for coin in portfolio:
        name = coin['name']
        price = coin['price']
        quantity = coin['quantity']

        if name not in holdings:
            holdings[name] = {
                "amount": 0,
                "cost": 0
            }

        if coin['operation'] == "BUY":
            holdings[name]['amount'] += quantity
            holdings[name]['cost'] += quantity * price
        else:
            average_price = holdings[name]['cost'] / holdings[name]['amount']

            cost = quantity * average_price
            revenue = quantity * price
            pnl = revenue - cost

            trades.append({
                "name": name,
                "quantity": quantity,
                "entry": average_price,
                "exit": price,
                "pnl": pnl
            })


            holdings[name]['amount'] -= quantity
            holdings[name]['cost'] -=  cost

    return trades


def view_pnl(portfolio):
    if not portfolio:
        print("Portfolio is emprty\n")
        return 

    trades = calculate_pnl(portfolio)

    if not trades:
        get_statistics(portfolio)
        return 

    print("\n=== P&L ===")
    print(
        f"{'Coin':<8}"
        f"{'Quantity':<11}"
        f"{'Entry price':<14}"
        f"{'Exit price':<14}"
        f"{'P&L':<8}"
    )
    total_pnl = 0 

    for trade in trades:
        print(
            f"{trade['name']:<8}"
            f"{trade['quantity']:<11g}"
            f"${trade['entry']:<13g}"
            f"${trade['exit']:<13g}"
            f"${trade['pnl']:<7.1f}"
        )
        total_pnl += trade['pnl']

    get_statistics(portfolio)
    print(f"Total realized P&L: ${total_pnl:.1f}")
