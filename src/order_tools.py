from data.orders import orders


def get_order_status(order_id: str):
    """
    Retrieve order information using an order ID.
    """

    order = orders.get(order_id)

    if order is None:
        return {
            "error": f"Order {order_id} was not found."
        }

    return order