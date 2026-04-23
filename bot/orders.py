from bot.client import get_client
import logging

logger = logging.getLogger(__name__)


def place_market_order(symbol, side, quantity):
    client = get_client()

    try:
        logger.info(f"[REQUEST] MARKET | {symbol} | {side} | qty={quantity}")

        response = client.create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=quantity
        )

        logger.info(f"[RESPONSE] MARKET | {response}")
        return response

    except Exception as e:
        logger.error(f"[ERROR] MARKET | {symbol} | {side} | {e}")
        raise


def place_limit_order(symbol, side, quantity, price):
    client = get_client()

    try:
        logger.info(
            f"[REQUEST] LIMIT | {symbol} | {side} | qty={quantity} | price={price}"
        )

        response = client.create_order(
            symbol=symbol,
            side=side,
            type="LIMIT",
            quantity=quantity,
            price=price,
            timeInForce="GTC"
        )

        logger.info(f"[RESPONSE] LIMIT | {response}")
        return response

    except Exception as e:
        logger.error(
            f"[ERROR] LIMIT | {symbol} | {side} | price={price} | {e}"
        )
        raise


def place_stop_limit_order(symbol, side, quantity, price, stop_price):
    client = get_client()

    try:
        logger.info(
            f"[REQUEST] STOP_LIMIT | {symbol} | {side} | qty={quantity} | price={price} | stop={stop_price}"
        )

        response = client.create_order(
            symbol=symbol,
            side=side,
            type="STOP_LOSS_LIMIT",
            quantity=quantity,
            price=price,
            stopPrice=stop_price,
            timeInForce="GTC"
        )

        logger.info(f"[RESPONSE] STOP_LIMIT | {response}")
        return response

    except Exception as e:
        logger.error(
            f"[ERROR] STOP_LIMIT | {symbol} | {side} | price={price} | stop={stop_price} | {e}"
        )
        raise