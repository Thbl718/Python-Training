# Requirements
# Write a function named calculate_portfolio_metrics that takes positions, market_prices and cash as arguments.

# For each asset, calculate:
# - Market value.
# - Unrealized P&L.
# - Total P&L.
# For the entire portfolio, calculate:
# - Total market value of inventory.
# - Total realized P&L.
# - Total unrealized P&L.
# - Total P&L.
# - Total portfolio value, including cash.
# New requirement: instead of returning a tuple as you did in Session 1, return a dictionary containing the aggregate metrics.

cash = 500_000

positions = {
    "COPPER": {
        "inventory": 20,
        "average_cost": 8000,
        "realized_pnl": 2000,
    },
    "ALUMINIUM": {
        "inventory": 50,
        "average_cost": 2500,
        "realized_pnl": -500,
    },
    "ZINC": {
        "inventory": 30,
        "average_cost": 3200,
        "realized_pnl": 1000,
    }
}

market_prices = {
    "COPPER": 8500,
    "ALUMINIUM": 2600,
    "ZINC": 3100,
}


def calculate_portfolio_metric(positions, market_prices, cash):
    portfolio_metrics = {
        "total_market_value" : 0,
        "total_realized_pnl" : 0,
        "total_unrealized_pnl" : 0,
    }

    for asset, position in positions.items():
        if asset not in market_prices:
            raise ValueError(f"No market price for {asset}")
        
        market_value = position["inventory"] * market_prices[asset]
        unrealized_pnl = position["inventory"] * (market_prices[asset] - position["average_cost"])
        total_pnl = unrealized_pnl + position["realized_pnl"]

        portfolio_metrics["total_market_value"] += market_value
        portfolio_metrics["total_realized_pnl"] += position["realized_pnl"]
        portfolio_metrics["total_unrealized_pnl"] += unrealized_pnl

        print(f"For {asset}: market value: ${market_value:,.2f}, unrealized_pnl: ${unrealized_pnl:,.2f} and total P&L: ${total_pnl:,.2f}")

    portfolio_metrics["total_portfolio_value"] = cash + portfolio_metrics["total_market_value"]
    portfolio_metrics["portfolio_pnl"] = portfolio_metrics["total_realized_pnl"] + portfolio_metrics["total_unrealized_pnl"]
    
    return portfolio_metrics

portfolio_metrics = calculate_portfolio_metric(positions, market_prices, cash)
for metric, value in portfolio_metrics.items():
    print(f"{metric} = ${value:,.2f}")


