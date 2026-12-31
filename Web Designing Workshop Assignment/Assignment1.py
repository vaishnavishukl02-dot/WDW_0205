order_id=111      #TASK-1
product="Keyboard"
quantity=3
price=29.99
is_cancelled=False
print(f"Order ID: {order_id}, Type: {type(order_id)}")
print(f"Product: {product}, Type: {type(product)}")
print(f"Quantity: {quantity}, Type: {type(quantity)}")
print(f"Price: {price}, Type: {type(price)}")
print(f"Is Cancelled: {is_cancelled}, Type: {type(is_cancelled)}")



#TASK-2
import math
price_per_notrbook=50.0
quantity=100
subtotal=price_per_notrbook*quantity
gst=subtotal*0.18
final_amount=subtotal+gst
print(f"Subtotal: {subtotal}")
print(f"10%GST: {gst}")
print(f"Final Amount: {final_amount}")
total_notebooks=100
carton_capacity=12
full_cartons=total_notebooks // carton_capacity
loose_units=total_notebooks%carton_capacity
print(f"{total_notebooks} notebooks = {full_cartons} full cartons and {loose_units} loose units.")
print("0.1+0.2==0.3 is", 0.1+0.2==0.3)
print("Fixed with round():", round(0.1+0.2, 1)==0.3)
print("Fixed with math.isclose():", math.isclose(0.1+0.2, 0.3))


#TASK-3
quantity=120
unit_price=100.0
if quantity>0 and unit_price>0:
    subtotal=quantity*unit_price
    if subtotal>=10000:
        discount_rate=0.10
    elif subtotal>=5000:
        discount_rate=0.05
    else:
        discount_rate=0.0
    discount_amount=subtotal*discount_rate
    subtotal_after_discount=subtotal-discount_amount
    print(f"Subtotal: {subtotal}")
    print(f"Discount({int(discount_rate*100)}%): {discount_amount}")
    print(f"Final Total: {subtotal_after_discount}")
else:
    print("Invalid order: Quantity and unit price must be greater than 0.")

#TASK-4

    from billing import calculate_subtotal, apply_discount, calculate_gst


orders = [
    ("Laptop", 1, 50000),
    ("Mouse", 0, 750),       
    ("Keyboard", 2, 1500),
    ("Monitor", -1, 12000),   
    ("USB Hub", 3, -500),     
    ("Headphones", 2, 2000),
]

grand_total = 0.0

print(f"{'#':<4} {'Product':<15} {'Subtotal':>10} {'Discount':>10} {'GST':>10} {'Final':>10}")
print("-" * 64)

for idx, (product, qty, unit_price) in enumerate(orders, start=1):
    
    if qty <= 0 or unit_price <= 0:
        continue

    subtotal = calculate_subtotal(qty, unit_price)
    discount = apply_discount(subtotal)
    taxable_amount = subtotal - discount
    gst = calculate_gst(taxable_amount)
    final_amount = taxable_amount + gst

    grand_total += final_amount

    print(
        f"{idx:<4} {product:<15} "
        f"{subtotal:>10.2f} {discount:>10.2f} {gst:>10.2f} {final_amount:>10.2f}"
    )

print("-" * 64)
print(f"{'Grand Total:':<53} {grand_total:>10.2f}")



#TASK-5
attempts = 0
max_attempts = 3
quantity = None

while attempts < max_attempts:
    user_input = input(f"Attempt {attempts + 1}/{max_attempts} - Enter quantity: ")
    attempts += 1

    try:
        value = int(user_input)
        if value > 0:
            quantity = value
            print(f"Valid quantity accepted: {quantity}")
            break
        else:
            print("Invalid input: Quantity must be a positive integer greater than 0.")
    except ValueError:
        print("Invalid input: Please enter a valid whole number.")

if quantity is None:
    print("Maximum attempts reached. No valid quantity entered.")



#TASK-6

    catalogue = ["Laptop", "Mouse", "Keyboard", "Monitor", "Headphones"]

search_item = input("Enter product name to search: ").strip()

for index, item in enumerate(catalogue, start=1):
    if item.lower() == search_item.lower():
        print(f"Product '{item}' found at position {index}.")
        break
else:
    print("Not stocked")