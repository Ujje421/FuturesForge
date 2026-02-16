import click
from bot.client import BinanceFuturesClient
from bot.orders import create_order_payload
from bot.validators import validate_inputs
from bot.logging_config import setup_logging

setup_logging()

@click.command()
@click.option("--symbol", required=False)
@click.option("--side", required=False)
@click.option("--order_type", required=False)
@click.option("--quantity", type=float, required=False)
@click.option("--price", type=float, required=False)
def main(symbol, side, order_type, quantity, price):

    if not symbol:
        click.echo("🔹 Interactive Mode Enabled")
        symbol = click.prompt("Symbol (e.g. BTCUSDT)")
        side = click.prompt("Side (BUY/SELL)").upper()
        order_type = click.prompt("Order Type (MARKET/LIMIT)").upper()
        quantity = click.prompt("Quantity", type=float)
        if order_type == "LIMIT":
            price = click.prompt("Price", type=float)

    try:
        validate_inputs(symbol, side, order_type, quantity, price)

        click.echo("\n===== ORDER SUMMARY =====")
        click.echo(f"Symbol: {symbol}")
        click.echo(f"Side: {side}")
        click.echo(f"Type: {order_type}")
        click.echo(f"Quantity: {quantity}")
        if order_type == "LIMIT":
            click.echo(f"Price: {price}")
        click.echo("========================\n")

        client = BinanceFuturesClient()
        payload = create_order_payload(symbol, side, order_type, quantity, price)
        response = client.place_order(**payload)

        click.echo("===== RESPONSE =====")
        click.echo(f"Order ID: {response.get('orderId')}")
        click.echo(f"Status: {response.get('status')}")
        click.echo(f"Executed Qty: {response.get('executedQty')}")
        click.echo(f"Avg Price: {response.get('avgPrice', 'N/A')}")
        click.echo("====================")
        click.echo("✅ Success")

    except Exception as e:
        click.echo(f"❌ Error: {str(e)}")

if __name__ == "__main__":
    main()
