order_tool = {
    "type": "function",
    "function": {
        "name": "get_order_status",
        "description": "Retrieve the current status and estimated delivery date of a customer order using its order ID.",
        "parameters": {
            "type": "object",
            "properties": {
                "order_id": {
                    "type": "string",
                    "description": "The customer's order ID, for example ORD-1001."
                }
            },
            "required": ["order_id"]
        }
    }
}