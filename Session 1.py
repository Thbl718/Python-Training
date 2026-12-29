# Requirements
# Write a program that calculates:
# - Remaining cash.
# - Remaining inventory.
# - Weighted average acquisition cost.
# - Realized P&L.
# - Unrealized P&L.
# - Total portfolio value.
# - Total P&L.

# Your program must:
# - Work with an arbitrary number of transactions.
# - Reject sales exceeding available inventory.
# - Reject purchases exceeding available cash.
# - Handle complete liquidation.
# - Reject negative quantities and prices.
# - Use at least two functions.
# - Avoid hardcoding intermediate results.

import math

initial_cash = 1_000_000

transactions = [
    ("BUY", 20, 8000),
    ("BUY", 30, 8500),
    ("SELL", 15, 9000),
    ("BUY", 10, 8200),
    ("SELL", 25, 8700),
]

market_price = 8600


def process_transactions(transactions, initial_cash):
    current_cash = initial_cash
    inventory = 0
    average_cost = 0
    realized_pnl = 0

    for side, qty, price in transactions:
        if side not in ("BUY", "SELL") or qty <= 0 or price < 0: #check if transaction is valid
            raise ValueError("Invalid transaction parameters")
        
        if side == "BUY":
            if current_cash < price * qty:
                print("Insufficient cash")
                continue
            average_cost = (qty * price + average_cost * inventory) / (qty + inventory)
            inventory += qty
            current_cash -= price * qty

        else:
            if inventory < qty:
                print("Insufficient inventory")
                continue
            inventory -= qty
            current_cash += price * qty
            realized_pnl += qty * (price - average_cost)
            if inventory == 0: 
                average_cost = 0

    return current_cash, inventory, average_cost, realized_pnl


def calculate_portfolio(
    current_cash, 
    inventory, 
    average_cost, 
    realized_pnl, 
    market_price,
):
    if market_price <= 0 or inventory < 0 or current_cash < 0 or average_cost < 0:
        raise ValueError("Invalid parameters")
    
    unrealized_pnl = inventory * (market_price - average_cost)
    portfolio_value = inventory * market_price + current_cash
    total_pnl = unrealized_pnl + realized_pnl

    return portfolio_value, unrealized_pnl, total_pnl

def evaluate_portfolio(transactions, initial_cash, market_price):
    current_cash, inventory, average_cost, realized_pnl = process_transactions(transactions, initial_cash)

    portfolio_value, unrealized_pnl, total_pnl = calculate_portfolio(
        current_cash, 
        inventory, 
        average_cost, 
        realized_pnl, 
        market_price
    )

    return (
        current_cash, 
        inventory, 
        average_cost, 
        realized_pnl, 
        portfolio_value, 
        unrealized_pnl, 
        total_pnl
    )

(
    current_cash, 
    inventory, 
    average_cost, 
    realized_pnl, 
    portfolio_value, 
    unrealized_pnl, 
    total_pnl,
 )  = evaluate_portfolio(transactions, initial_cash, market_price)


 #  coherency check : Portfolio value - initial cash = unrealized PnL + realized PnL
portfolio_value_less_initial_cash = portfolio_value - initial_cash
if not math.isclose(portfolio_value_less_initial_cash, total_pnl, rel_tol=0, abs_tol=0.01):
    print(f"Something has gone wrong, difference is {portfolio_value_less_initial_cash - total_pnl}")

print(f"Remaining cash is {current_cash:,.2f} and remaining inventory is {inventory:,.2f}.")
print(f"Average weighted cost is {average_cost:,.2f}, Realized P&L is {realized_pnl:,.2f}, Unrealized Pnl is {unrealized_pnl:,.2f}, Total PnL is {total_pnl:,.2f}")
print(f"Portfolio value is {portfolio_value:,.2f}")

test_transactions = []

current_cash, inventory, average_cost, realized_pnl, portfolio_value, unrealized_pnl, total_pnl  = evaluate_portfolio(test_transactions, initial_cash, market_price)

assert current_cash == 1_000_000, "Incorrect remaining cash"
assert inventory == 0, "Incorrect inventory"
assert average_cost == 0, "Incorrect average cost"
assert realized_pnl == 0, "Incorrect realized PnL"
assert portfolio_value == 1000000, "Incorrect portfolio value"
assert unrealized_pnl == 0, "Incorrect unrealized PnL"
assert total_pnl == 0, "Incorrect total PnL"

test_liquidation = [
    ("BUY", 10, 8000),
    ("BUY", 10, 8200),
    ("SELL", 20, 8500),
]

current_cash, inventory, average_cost, realized_pnl, portfolio_value, unrealized_pnl, total_pnl  = evaluate_portfolio(test_liquidation, initial_cash, market_price)

assert inventory == 0, "Incorrect inventory"
assert unrealized_pnl == 0, "Incorrect unrealized PnL"
assert current_cash == 1008000, "Incorrect cash"
assert average_cost == 0, "Incorrect average cost"
assert total_pnl == 8000, "Incorrect total PnL"
assert realized_pnl == 8000, "Incorrect realized PnL"
assert portfolio_value == 1008000, "Incorrect portfolio value"

test_oversell = [
    ("BUY", 10, 8000),
    ("BUY", 10, 8200),
    ("SELL", 20, 8500),
    ("SELL", 5, 8500)
]

current_cash, inventory, average_cost, realized_pnl, portfolio_value, unrealized_pnl, total_pnl  = evaluate_portfolio(test_oversell, initial_cash, market_price)

assert inventory == 0, "Incorrect inventory"
assert unrealized_pnl == 0, "Incorrect unrealized PnL"
assert current_cash == 1_008_000, "Incorrect cash"
assert average_cost == 0, "Incorrect average cost"
assert total_pnl == 8000, "Incorrect total PnL"
assert realized_pnl == 8000, "Incorrect realized PnL"
assert portfolio_value == 1_008_000, "Incorrect portfolio value"

test_buy_after_liquidation = [
    ("BUY", 10, 8000),
    ("BUY", 10, 8200),
    ("SELL", 20, 8500),
    ("BUY", 15, 8300)
]

current_cash, inventory, average_cost, realized_pnl, portfolio_value, unrealized_pnl, total_pnl  = evaluate_portfolio(test_buy_after_liquidation, initial_cash, market_price)

assert inventory == 15, "Incorrect inventory"
assert unrealized_pnl == 4500, "Incorrect unrealized PnL"
assert current_cash == 883_500, "Incorrect cash"
assert average_cost == 8300, "Incorrect average cost"
assert total_pnl == 12500, "Incorrect total PnL"
assert realized_pnl == 8000, "Incorrect realized PnL"
assert portfolio_value == 1_012_500, "Incorrect portfolio value"

print("All tests passed successfully")