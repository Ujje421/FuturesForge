import logging

logger = logging.getLogger(__name__)

def create_order_payload(symbol, side, order_type, quantity, price=None):
    payload = {
        "symbol": symbol.upper(),
        "side": side.upper(),
        "type": order_type.upper(),
        "quantity": quantity,
    }

    if order_type.upper() == "LIMIT":
        payload["price"] = price
        payload["timeInForce"] = "GTC"

    logger.info(f"Payload: {payload}")
    return payload
