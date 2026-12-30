from processors.normal_order import NormalOrder
from processors.fragile_order import FragileOrder
from processors.express_order import ExpressOrder


order = {"order_id": "ORD-101", "product": "Laptop", "amount": 75000}


print("NORMAL ORDER")

normal = NormalOrder()
normal.process_order(order)


print("\nFRAGILE ORDER")

fragile = FragileOrder()
fragile.process_order(order)


print("\nEXPRESS ORDER")

express = ExpressOrder()
express.process_order(order)
