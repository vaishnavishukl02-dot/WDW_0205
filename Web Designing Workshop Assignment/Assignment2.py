def calculate_subtotal(quantity, unit_price): #TASK-1
    """Calculates and returns the subtotal before discount and tax."""
    return quantity * unit_price


def apply_discount(subtotal):
    """
    Calculates and returns the discount amount based on Day 1 slabs.
    Update the threshold amounts and percentages below to match your Day 1 rules.
    """
    if subtotal >= 5000:
        discount_rate = 0.20  # Example: 20% discount
    elif subtotal >= 2000:
        discount_rate = 0.10  # Example: 10% discount
    elif subtotal >= 1000:
        discount_rate = 0.05  # Example: 5% discount
    else:
        discount_rate = 0.0

    return subtotal * discount_rate
def calculate_gst(amount, rate=0.18):
    """Calculates and returns the GST amount using a default rate of 18%."""
    return amount * rate


#TASK-2
def generate_invoice(customer, *items, **options):
    # Extract optional parameters with default values
    gst_rate = options.get("gst_rate", 0.18)
    currency = options.get("currency", "INR")

    invoice_lines = []
    subtotal = 0.0

    # Process each (product, qty, price) tuple
    for product, qty, price in items:
        line_total = qty * price
        subtotal += line_total
        invoice_lines.append({
            "product": product,
            "qty": qty,
            "price": price,
            "line_total": round(line_total, 2)
        })

    # Calculate tax and grand total
    gst_amount = subtotal * gst_rate
    grand_total = subtotal + gst_amount

    return {
        "customer": customer,
        "currency": currency,
        "invoice_lines": invoice_lines,
        "subtotal": round(subtotal, 2),
        "gst_amount": round(gst_amount, 2),
        "grand_total": round(grand_total, 2)
    }


# --- Example Usage ---
result = generate_invoice(
    "Aarav Sharma",
    ("Laptop", 1, 50000),
    ("Mouse", 2, 750),
    gst_rate=0.18,
    currency="INR"
)

print(result)


#TASK-3
import math
from datetime import datetime

# Sample invoice data (from T2)
invoice = {
    "customer": "Aarav Sharma",
    "currency": "INR",
    "invoice_lines": [
        {"product": "Mouse", "qty": 2, "price": 750, "line_total": 1500.0},
        {"product": "Laptop", "qty": 1, "price": 50000, "line_total": 50000.0},
        {"product": "USB Cable", "qty": 3, "price": 299.5, "line_total": 898.5}
    ],
    "grand_total": 61829.23
}

# 1. Sort invoice lines by line_total in descending order using sorted() + lambda
sorted_lines = sorted(
    invoice["invoice_lines"],
    key=lambda line: line["line_total"],
    reverse=True
)

# 2. Round the payable amount up to the next rupee using math.ceil()
payable_amount = math.ceil(invoice["grand_total"])

# 3. Get and print the current invoice date using datetime
invoice_date = datetime.now().strftime("%Y-%m-%d")

print(f"Invoice Date: {invoice_date}")
print("Sorted Invoice Lines (Descending):")
for line in sorted_lines:
    print(f" - {line['product']}: {line['line_total']}")
print(f"Payable Amount (Rounded Up): {invoice['currency']} {payable_amount}")


#TASK-4
from billing import calculate_subtotal, apply_discount, calculate_gst


class Product:
    def __init__(self, name, category, unit_price):
        self.name = name
        self.category = category
        self.unit_price = float(unit_price)

    def __str__(self):
        return f"{self.name} ({self.category}) - INR {self.unit_price:.2f}"


class Order:
    def __init__(self, order_id, product, quantity):
        self.order_id = order_id
        self.product = product
        self.quantity = int(quantity)

    def total(self):
        """Calculates the final order total by reusing billing.py functions."""
        subtotal = calculate_subtotal(self.quantity, self.product.unit_price)
        discount = apply_discount(subtotal)
        taxable_amount = subtotal - discount
        gst = calculate_gst(taxable_amount)
        return round(taxable_amount + gst, 2)

    @classmethod
    def from_row(cls, row):
        """Creates an Order instance from a dictionary row."""
        product = Product(
            name=row["name"],
            category=row["category"],
            unit_price=row["unit_price"]
        )
        return cls(
            order_id=row["order_id"],
            product=product,
            quantity=row["quantity"]
        )


# --- Example Usage ---
sample_row = {
    "order_id": "ORD-101",
    "name": "Wireless Keyboard",
    "category": "Electronics",
    "unit_price": 1500,
    "quantity": 2
}

order = Order.from_row(sample_row)
print(order.product)
print(f"Order {order.order_id} Total: INR {order.total()}")

#TASK-5
from billing import calculate_subtotal, apply_discount, calculate_gst


class Product:
    def __init__(self, name, category, unit_price):
        self.name = name
        self.category = category
        self.unit_price = float(unit_price)

    def __str__(self):
        return f"{self.name} ({self.category}) - INR {self.unit_price:.2f}"


class Order:
    def __init__(self, order_id, product, quantity):
        self.order_id = order_id
        self.product = product
        self.quantity = int(quantity)

    def total(self):
        """Calculates the standard final order total."""
        subtotal = calculate_subtotal(self.quantity, self.product.unit_price)
        discount = apply_discount(subtotal)
        taxable_amount = subtotal - discount
        gst = calculate_gst(taxable_amount)
        return round(taxable_amount + gst, 2)

    @classmethod
    def from_row(cls, row):
        product = Product(
            name=row["name"],
            category=row["category"],
            unit_price=row["unit_price"]
        )
        return cls(
            order_id=row["order_id"],
            product=product,
            quantity=row["quantity"]
        )


class PremiumOrder(Order):
    def total(self):
        """Overrides total() to apply an extra 3% discount before GST using super()."""
        # Get the standard total (which already includes 18% GST) from the parent class
        standard_total_with_gst = super().total()

        # Recover the pre-GST taxable amount, apply the extra 3% discount, and re-add GST
        taxable_amount = standard_total_with_gst / 1.18
        discounted_taxable = taxable_amount * 0.97
        final_total = discounted_taxable + calculate_gst(discounted_taxable)

        return round(final_total, 2)


# --- Polymorphism Demonstration ---
p1 = Product("Laptop", "Electronics", 50000)
p2 = Product("Headphones", "Audio", 2000)

orders = [
    Order("ORD-101", p1, 1),
    PremiumOrder("ORD-102", p1, 1),
    Order("ORD-103", p2, 2),
    PremiumOrder("ORD-104", p2, 2)
]

for order in orders:
    order_type = type(order).__name__
    print(f"{order.order_id} ({order_type}): INR {order.total()}")

    #TASK-6
class Product:
    def __init__(self, name, category, unit_price, stock=0):
        self.name = name
        self.category = category
        self.unit_price = float(unit_price)
        self.__stock = int(stock)  # Private attribute

    @property
    def stock(self):
        """Read-only property to safely access the private __stock attribute."""
        return self.__stock

    def reduce_stock(self, qty):
        """Reduces stock by qty or raises ValueError if stock is insufficient."""
        if qty <= 0:
            raise ValueError("Quantity to reduce must be greater than zero.")
        if qty > self.__stock:
            raise ValueError(
                f"Insufficient stock for {self.name}: requested {qty}, available {self.__stock}."
            )
        self.__stock -= qty

    def __str__(self):
        return f"{self.name} ({self.category}) - INR {self.unit_price:.2f} [Stock: {self.__stock}]"


# --- Demonstration with try/except ---
laptop = Product("Laptop", "Electronics", 50000, stock=5)
print(laptop)

try:
    # Valid stock reduction
    laptop.reduce_stock(3)
    print(f"After selling 3 units, remaining stock: {laptop.stock}")

    # Attempt to reduce more than available (will raise ValueError)
    laptop.reduce_stock(4)
    print(f"After selling 4 units, remaining stock: {laptop.stock}")
except ValueError as e:
    print(f"Error caught: {e}")

print(f"Final verified stock: {laptop.stock}")