cash = 1_000_000

positions = {}

transactions = [
    ("BUY", "COPPER", 20, 8000),
    ("BUY", "ALUMINIUM", 50, 2500),
    ("BUY", "COPPER", 30, 8500),
    ("BUY", "ZINC", 40, 3200),
    ("BUY", "ALUMINIUM", 10, 2600),
]


def initialize_position(positions, asset):
    if asset not in positions:
        positions[asset] = {
            "inventory" : 0,
            "average_cost" : 0,
            "realized_pnl" : 0,
        }

def process_buy(positions, cash, asset, qty, price):
    if qty <= 0 or price <= 0:
        raise ValueError("Invalide price or quantity")
    if price * qty > cash:
        raise ValueError("Insufficient available cash")
    initialize_position(positions, asset)
    position = position[asset]
    position["average_cost"] = (position["average_cost"] * position["inventory"] + qty * price) / (qty + position["inventory"])
    position["inventory"] += qty
    cash -= price * qty
    return cash


for side, asset, qty, price in transactions:
    cash = process_buy(positions, cash, asset, qty, price)

print(positions)
print(cash)

# Your function must:
# - Validate that quantity and price are strictly positive.
# - Reject a purchase exceeding available cash by raising a ValueError.
# - Initialize the asset's position if it does not exist, using your previous function.
# - Calculate the new weighted average acquisition cost.
# - Update the inventory.
# - Deduct the purchase cost from cash.
# - Return the remaining cash.
# - Leave realized P&L unchanged.
# Then iterate through the transactions and call your function for each purchase.