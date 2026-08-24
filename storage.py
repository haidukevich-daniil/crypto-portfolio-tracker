import json

def save_portfolio(portfolio):
    with open("portfolio.json", "w") as file:
        json.dump(portfolio, file, indent=4)


def load_portfolio():
    try:
        with open("portfolio.json", "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return [] 