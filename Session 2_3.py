# The function must:
# - Check whether the asset already exists.
# - Create a position if it doesn't exist.
# - Initialize inventory, average cost and realized P&L to zero.
# - Leave existing positions untouched.
# - Modify the original dictionary in place.
# - Have no explicit return statement.
# Then iterate through assets and call your function for each asset.


positions = {}

assets = [
    "COPPER",
    "ALUMINIUM",
    "COPPER",
    "ZINC",
    "ALUMINIUM",
    "GOLD",
]

def initialize_position(positions, asset):
    if asset not in positions:
        positions[asset] = {
            "inventory" : 0,
            "average_cost" : 0,
            "realized_pnl" : 0,
        }


for asset in assets:
    initialize_position(positions, asset)

print(positions)

assert positions["COPPER"]["inventory"] == 0
assert positions["GOLD"]["average_cost"] == 0
assert positions["ZINC"]["realized_pnl"] == 0
assert positions["COPPER"] is not positions["ZINC"]

assert positions["ZINC"]["inventory"] == 0

positions["COPPER"]["inventory"] = 100
initialize_position(positions, "COPPER")
assert positions["COPPER"]["inventory"] == 100

assert len(positions) == 4

