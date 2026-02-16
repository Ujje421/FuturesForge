def validate_inputs(symbol, side, order_type, quantity, price):

    if not symbol:
        raise ValueError("Symbol required")

    if side.upper() not in ["BUY", "SELL"]:
        raise ValueError("Side must be BUY or SELL")

    if order_type.upper() not in ["MARKET", "LIMIT"]:
        raise ValueError("Order type must be MARKET or LIMIT")

    if quantity <= 0:
        raise ValueError("Quantity must be > 0")

    if order_type.upper() == "LIMIT":
        if price is None or price <= 0:
            raise ValueError("Price required for LIMIT order")
