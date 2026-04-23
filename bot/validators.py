from bot.client import get_client

def validate_symbol(symbol):
    if not symbol.endswith("USDT"):
        raise ValueError("Symbol must end with USDT (e.g., BTCUSDT)")


def validate_quantity(quantity):
    if quantity <= 0:
        raise ValueError("Quantity must be greater than 0")


def validate_price(order_type, price):
    if order_type == "LIMIT" and price is None:
        raise ValueError("Price is required for LIMIT orders")
    

def validate_price_range(symbol, price):
    client = get_client()

    current_price = float(client.get_symbol_ticker(symbol=symbol)["price"])

    lower = current_price * 0.8
    upper = current_price * 1.2

    if not (lower <= price <= upper):
        raise ValueError(
            f"❌ Price {price} is too far from market price {current_price:.2f}\n"
            f"👉 Allowed range: {lower:.2f} - {upper:.2f}"
        )

    return current_price