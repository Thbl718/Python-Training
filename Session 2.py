# Requirements
# Write a function named calculate_portfolio_value that:
# 1. Takes both dictionaries as arguments.
# 2. Calculates the market value of each position.
# 3. Prints the asset name and its market value.
# 4. Returns the total market value of the portfolio.
# 5. Raises a ValueError if an asset in the inventory has no corresponding market price.
# 6. Works with an arbitrary number of assets.


inventory = {
    "COPPER": 20,
    "ALUMINIUM": 50,
    "ZINC": 30,
}

market_prices = {
    "COPPER": 8500,
    "ALUMINIUM": 2600,
    "ZINC": 3100,
}

def calculate_portfolio(inventory, market_prices):
    portfolio_value = 0
    for asset, qty in inventory.items():
        if market_prices.get(asset) is None:
            raise ValueError(f"No market data for {asset}")
        asset_market_value = market_prices[asset] * qty
        portfolio_value += asset_market_value
        print(f"The market value of {asset} inventory is ${asset_market_value:,.2f}.")
    return portfolio_value

portfolio_value = calculate_portfolio(inventory, market_prices)
assert portfolio_value == 393_000, "Portfolio value is incorrect"
print(f"The portfolio value is ${portfolio_value:,.2f}.")
