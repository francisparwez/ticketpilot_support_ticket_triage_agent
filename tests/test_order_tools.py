from src.order_tools import get_order_status


# Test an existing order
print("Existing order:")
print(get_order_status("ORD-1001"))


# Test a non-existing order
print("\nMissing order:")
print(get_order_status("ORD-9999"))