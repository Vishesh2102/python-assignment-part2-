import copy

# ==========================================
# Provided Data (Do not modify)
# ==========================================
menu = {
    "Paneer Tikka":   {"category": "Starters",  "price": 180.0, "available": True},
    "Chicken Wings":  {"category": "Starters",  "price": 220.0, "available": False},
    "Veg Soup":       {"category": "Starters",  "price": 120.0, "available": True},
    "Butter Chicken": {"category": "Mains",     "price": 320.0, "available": True},
    "Dal Tadka":      {"category": "Mains",     "price": 180.0, "available": True},
    "Veg Biryani":    {"category": "Mains",     "price": 250.0, "available": True},
    "Garlic Naan":    {"category": "Mains",     "price":  40.0, "available": True},
    "Gulab Jamun":    {"category": "Desserts",  "price":  90.0, "available": True},
    "Rasgulla":       {"category": "Desserts",  "price":  80.0, "available": True},
    "Ice Cream":      {"category": "Desserts",  "price": 110.0, "available": False},
}

inventory = {
    "Paneer Tikka":   {"stock": 10, "reorder_level": 3},
    "Chicken Wings":  {"stock":  8, "reorder_level": 2},
    "Veg Soup":       {"stock": 15, "reorder_level": 5},
    "Butter Chicken": {"stock": 12, "reorder_level": 4},
    "Dal Tadka":      {"stock": 20, "reorder_level": 5},
    "Veg Biryani":    {"stock":  6, "reorder_level": 3},
    "Garlic Naan":    {"stock": 30, "reorder_level": 10},
    "Gulab Jamun":    {"stock":  5, "reorder_level": 2},
    "Rasgulla":       {"stock":  4, "reorder_level": 3},
    "Ice Cream":      {"stock":  7, "reorder_level": 4},
}

sales_log = {
    "2025-01-01": [
        {"order_id": 1,  "items": ["Paneer Tikka", "Garlic Naan"],          "total": 220.0},
        {"order_id": 2,  "items": ["Gulab Jamun", "Veg Soup"],              "total": 210.0},
        {"order_id": 3,  "items": ["Butter Chicken", "Garlic Naan"],        "total": 360.0},
    ],
    "2025-01-02": [
        {"order_id": 4,  "items": ["Dal Tadka", "Garlic Naan"],             "total": 220.0},
        {"order_id": 5,  "items": ["Veg Biryani", "Gulab Jamun"],           "total": 340.0},
    ],
    "2025-01-03": [
        {"order_id": 6,  "items": ["Paneer Tikka", "Rasgulla"],             "total": 260.0},
        {"order_id": 7,  "items": ["Butter Chicken", "Veg Biryani"],        "total": 570.0},
        {"order_id": 8,  "items": ["Garlic Naan", "Gulab Jamun"],           "total": 130.0},
    ],
    "2025-01-04": [
        {"order_id": 9,  "items": ["Dal Tadka", "Garlic Naan", "Rasgulla"], "total": 300.0},
        {"order_id": 10, "items": ["Paneer Tikka", "Gulab Jamun"],          "total": 270.0},
    ],
}

# ==========================================
# Task 1: Explore the Menu
# ==========================================
print("\n--- Task 1: Menu Exploration ---")

# Defining categories manually to ensure the correct order
categories = ["Starters", "Mains", "Desserts"]

for cat in categories:
    print(f"===== {cat} =====")
    for item, details in menu.items():
        if details["category"] == cat:
            availability = "Available" if details["available"] else "Unavailable"
            print(f"{item:<18} ₹{details['price']:>6.2f}   [{availability}]")

# Menu Statistics
total_items = len(menu)
available_count = sum(1 for item in menu.values() if item["available"])

# Finding the most expensive item
expensive_item = ""
max_price = 0
for name, data in menu.items():
    if data["price"] > max_price:
        max_price = data["price"]
        expensive_item = name

print(f"\nTotal items: {total_items}")
print(f"Total available: {available_count}")
print(f"Most Expensive: {expensive_item} (₹{max_price})")

print("Items under ₹150:")
for name, data in menu.items():
    if data["price"] < 150:
        print(f" - {name}: ₹{data['price']}")


# ==========================================
# Task 2: Cart Operations
# ==========================================
print("\n--- Task 2: Cart Operations ---")
cart = []

def add_to_cart(item_name, qty):
    # Logic: Check menu existence and availability first
    if item_name not in menu:
        print(f"X Error: '{item_name}' not found on menu.")
        return
    if not menu[item_name]["available"]:
        print(f"X Error: '{item_name}' is currently unavailable.")
        return

    # Check if it's already in cart to update quantity
    for entry in cart:
        if entry["item"] == item_name:
            entry["quantity"] += qty
            print(f"Updated '{item_name}' quantity to {entry['quantity']}.")
            return
    
    # If not in cart, add new entry
    cart.append({
        "item": item_name, 
        "quantity": qty, 
        "price": menu[item_name]["price"]
    })
    print(f"Added {qty}x '{item_name}' to cart.")

def remove_from_cart(item_name):
    for i, entry in enumerate(cart):
        if entry["item"] == item_name:
            cart.pop(i)
            print(f"Removed '{item_name}' from cart.")
            return
    print(f"X Error: '{item_name}' not in cart.")

# Simulation Steps
add_to_cart("Paneer Tikka", 2)
add_to_cart("Gulab Jamun", 1)
add_to_cart("Paneer Tikka", 1)
add_to_cart("Mystery Burger", 1)
add_to_cart("Chicken Wings", 1)
remove_from_cart("Gulab Jamun")

# Final Order Summary
print("\n========== Order Summary ==========")
subtotal = 0
for entry in cart:
    item_total = entry["quantity"] * entry["price"]
    subtotal += item_total
    print(f"{entry['item']:<18} x{entry['quantity']}    ₹{item_total:>7.2f}")

gst = subtotal * 0.05
total_payable = subtotal + gst

print("-" * 35)
print(f"{'Subtotal:':<22} ₹{subtotal:>7.2f}")
print(f"{'GST (5%):':<22} ₹{gst:>7.2f}")
print(f"{'Total Payable:':<22} ₹{total_payable:>7.2f}")
print("=" * 35)


# ==========================================
# Task 3: Inventory Tracker with Deep Copy
# ==========================================
print("\n--- Task 3: Inventory Tracker ---")

# Step 1: Deep copy backup
inventory_backup = copy.deepcopy(inventory)

# Demonstration of deep copy independence
inventory["Paneer Tikka"]["stock"] = 999
print(f"Original Stock (Modified): {inventory['Paneer Tikka']['stock']}")
print(f"Backup Stock (Unchanged):  {inventory_backup['Paneer Tikka']['stock']}")

# Restoring original state as per requirement
inventory = copy.deepcopy(inventory_backup)

# Step 2: Deduct cart items from inventory
print("\nProcessing order fulfilment...")
for cart_item in cart:
    name = cart_item["item"]
    qty_to_buy = cart_item["quantity"]
    
    if name in inventory:
        current_stock = inventory[name]["stock"]
        if current_stock < qty_to_buy:
            print(f"⚠ Warning: Insufficient stock for {name}. Only {current_stock} available.")
            inventory[name]["stock"] = 0
        else:
            inventory[name]["stock"] -= qty_to_buy

# Step 3: Reorder Alerts
for item, info in inventory.items():
    if info["stock"] <= info["reorder_level"]:
        print(f"⚠ Reorder Alert: {item} — Only {info['stock']} unit(s) left (reorder level: {info['reorder_level']})")


# ==========================================
# Task 4: Daily Sales Log Analysis
# ==========================================
print("\n--- Task 4: Sales Log Analysis ---")

# Add new data for Jan 5th
sales_log["2025-01-05"] = [
    {"order_id": 11, "items": ["Butter Chicken", "Gulab Jamun", "Garlic Naan"], "total": 490.0},
    {"order_id": 12, "items": ["Paneer Tikka", "Rasgulla"],                     "total": 260.0},
]

daily_revenue = {}
item_frequency = {}
best_day = ""
max_revenue = 0

for date, orders in sales_log.items():
    day_total = 0
    for order in orders:
        day_total += order["total"]
        
        # Tracking item frequency
        for item in order["items"]:
            item_frequency[item] = item_frequency.get(item, 0) + 1
            
    daily_revenue[date] = day_total
    
    # Track best day
    if day_total > max_revenue:
        max_revenue = day_total
        best_day = date

# Print Revenue Table
print(f"{'Date':<12} | {'Revenue':<10}")
print("-" * 25)
for date, rev in daily_revenue.items():
    print(f"{date:<12} | ₹{rev:>8.2f}")

print(f"\nBest-selling day: {best_day} (₹{max_revenue:.2f})")

# Finding most ordered item
most_ordered = max(item_frequency, key=item_frequency.get)
print(f"Most ordered item: {most_ordered} ({item_frequency[most_ordered]} times)")

# Numbered list of all orders using enumerate
print("\nFull Order History:")
counter = 1
for date, orders in sales_log.items():
    for order in orders:
        items_str = ", ".join(order["items"])
        print(f"{counter}. [{date}] Order #{order['order_id']} — ₹{order['total']:.2f} — Items: {items_str}")
        counter += 1