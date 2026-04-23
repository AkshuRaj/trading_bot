import argparse
from bot.orders import (
    place_market_order,
    place_limit_order,
    place_stop_limit_order
)
from bot.validators import (
    validate_symbol,
    validate_quantity,
    validate_price,
    validate_price_range
)
from bot.logging_config import setup_logging
from rich.console import Console
from rich.table import Table


def main():
    setup_logging()

    console = Console()

    parser = argparse.ArgumentParser(description="Trading Bot CLI")

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True, choices=["BUY", "SELL"])
    parser.add_argument("--type", required=True, choices=["MARKET", "LIMIT", "STOP"])
    parser.add_argument("--quantity", required=True, type=float)
    parser.add_argument("--price", type=float)
    parser.add_argument("--stop-price", type=float)

    args = parser.parse_args()

    try:
        # ✅ Basic validations
        validate_symbol(args.symbol)
        validate_quantity(args.quantity)
        validate_price(args.type, args.price)

        # ✅ Smart price validation
        if args.type in ["LIMIT", "STOP"]:
            validate_price_range(args.symbol, args.price)

        # ✅ Execute order
        if args.type == "MARKET":
            response = place_market_order(args.symbol, args.side, args.quantity)

        elif args.type == "LIMIT":
            response = place_limit_order(
                args.symbol, args.side, args.quantity, args.price
            )

        elif args.type == "STOP":
            if args.price is None or args.stop_price is None:
                raise ValueError("STOP order requires --price and --stop-price")

            response = place_stop_limit_order(
                args.symbol,
                args.side,
                args.quantity,
                args.price,
                args.stop_price
            )

        # =========================
        # 🎨 ORDER SUMMARY TABLE
        # =========================
        summary_table = Table(title="📊 Order Summary")

        summary_table.add_column("Field", style="cyan")
        summary_table.add_column("Value", style="green")

        summary_table.add_row("Symbol", args.symbol)
        summary_table.add_row("Side", args.side)
        summary_table.add_row("Type", args.type)
        summary_table.add_row("Quantity", str(args.quantity))

        if args.type in ["LIMIT", "STOP"]:
            summary_table.add_row("Price", str(args.price))

        if args.type == "STOP":
            summary_table.add_row("Stop Price", str(args.stop_price))

        console.print(summary_table)

        # =========================
        # 📦 RESPONSE TABLE
        # =========================
        response_table = Table(title="📦 Order Response")

        response_table.add_column("Field", style="cyan")
        response_table.add_column("Value", style="magenta")

        response_table.add_row("Order ID", str(response.get("orderId")))
        response_table.add_row("Status", response.get("status"))
        response_table.add_row("Executed Qty", str(response.get("executedQty")))
        response_table.add_row("Avg Price", str(response.get("avgPrice")))

        console.print(response_table)

        console.print("✅ Order executed successfully", style="bold green")

    except Exception as e:
        console.print(f"❌ Error: {e}", style="bold red")


if __name__ == "__main__":
    main()