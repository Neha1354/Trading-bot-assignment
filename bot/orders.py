import logging


def execute_order(client, symbol, side, order_type, quantity, price=None):
    print("\n===== ORDER SUMMARY =====")
    print(f"Symbol: {symbol}")
    print(f"Side: {side}")
    print(f"Type: {order_type}")
    print(f"Quantity: {quantity}")
    if price:
        print(f"Price: {price}")

    try:
        response = client.place_order(symbol, side, order_type, quantity, price)

        print("\n===== RESPONSE =====")
        print(f"Order ID: {response.get('orderId')}")
        print(f"Status: {response.get('status')}")
        print(f"Executed Qty: {response.get('executedQty')}")
        print(f"Avg Price: {response.get('avgPrice', 'N/A')}")

        print("\nSUCCESS: Order placed successfully")
        logging.info("Order executed successfully")

    except Exception as e:
        print(f"\nERROR: {str(e)}")
        logging.error(f"Execution failed: {str(e)}")