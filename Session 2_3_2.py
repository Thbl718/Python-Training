import math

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
    position = positions[asset]
    position["average_cost"] = (position["average_cost"] * position["inventory"] 
                                + qty * price
                                ) / (qty + position["inventory"])
    position["inventory"] += qty
    cash -= price * qty
    return cash


for side, asset, qty, price in transactions:
    cash = process_buy(positions, cash, asset, qty, price)

print(positions)
print(cash)


assert cash == 306_000

assert len(positions) == 3

assert positions["COPPER"]["inventory"] == 50
assert positions["COPPER"]["average_cost"] == 8300

assert positions["ALUMINIUM"]["inventory"] == 60
assert math.isclose(
    positions["ALUMINIUM"]["average_cost"],
    151_000 / 60
)

assert positions["ZINC"]["inventory"] == 40
assert positions["ZINC"]["average_cost"] == 3200

for position in positions.values():
    assert position["realized_pnl"] == 0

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