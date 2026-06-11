from write import save_products, save_bill

# Print the header of bill
def print_bill_header(bill_type, customer_or_admin):
    print("\n======", "SALE BILL" if bill_type == "sale" else "PURCHASE BILL", "======")
    print("Admin: " + customer_or_admin)
    print("%-25s %-10s %s" % ("Product", "Quantity", "Price"))
    print("-" * 50)

# Print each item in bill
def print_bill_items(items):
    for item in items:
        print("%-25s %-10d Rs. %.2f" % (
            item["product"], item["quantity"], item["price"]))

# Print the footer with total amount 
def print_bill_footer(total):
    print("-" * 50)
    print("Total Amount: Rs. %.2f" % total)
    print("===========================\n")

# Print the complete bill with header, items, and footer
def print_bill(bill_type, customer_or_admin, items, total):
    print_bill_header(bill_type, customer_or_admin)
    print_bill_items(items)
    print_bill_footer(total)

# Calculate selling price as double the cost price 
def calculate_selling_price(cost_price):
    return cost_price * 2

# Display all avialble product in format table
def display_products(products):
    print("\nAvailable Products:\n")
    print("%-25s %-15s %-10s %-15s %s" % ("Product", "Brand", "Stock", "Selling Price", "Origin"))
    print("-" * 80)
    for name in products:
        details = products[name]
        selling_price = calculate_selling_price(details['cost_price'])
        print("%-25s %-15s %-10d Rs. %-12.2f %s" % (
            name, details['brand'], details['stock'], selling_price, details['origin']))

#Validates that name contains only letter and spaces
def validate_name(name):
    return name.replace(" ", "").isalpha()

# Repeatedly ask for valid name of customer
def get_customer_name():
    while True:
        try:
            customer = input("Enter customer name: ")
            if validate_name(customer):
                return customer
            print("Invalid name. Only letters and spaces allowed.")
        except KeyboardInterrupt:
            raise

# Repeatedly ask for valid product quantity
def get_product_quantity():
    while True:
        try:
            qty = int(input("Enter quantity: "))
            if qty > 0:
                return qty
            print("Quantity must be positive.")
        except ValueError:
            print("Invalid input. Please enter a number.")

# Handle the sale logic for single product
def process_sale_item(products, pname, items, total_price):
    try:
        qty = get_product_quantity()
        free = qty // 3
        total_units = qty + free
        stock = products[pname]["stock"]
        price = calculate_selling_price(products[pname]["cost_price"])

        if total_units > stock:
            actual_free = max(0, stock - qty)
            total_units = stock
            print("Only %d units available. Giving %d free item(s)." % (stock, actual_free))
            free_items_lost = free - actual_free
            if qty > stock:
                print("Not enough stock to fulfill purchase.")
                return total_price, free_items_lost
        else:
            free_items_lost = 0

        products[pname]["stock"] = stock - total_units
        cost = qty * price
        total_price += cost
        items.append({"product": pname, "quantity": total_units, "price": cost})
        print("%s: Sold %d + %d free = %d | Price: Rs. %d" %
              (pname, qty, free - free_items_lost, total_units, int(cost)))
        return total_price, free_items_lost
    except Exception as e:
        print("Error processing sale: " + str(e))
        return total_price, 0

# Handle complete sale operation
def sell_products(products):
    try:
        customer = get_customer_name()
        items = []
        total_price = 0
        pending_free_items = 0

        while True:
            display_products(products)
            pname = input("Enter product to sell (or 'done'): ")
            if pname.lower() == "done":
                break

            #Case-insenstive product watch
            matching_products = []
            normalized_input = pname.lower().replace(" ", "")
            for name in products:
                if name.lower().replace(" ", "") == normalized_input:
                    matching_products.append(name)

            if len(matching_products) == 0:
                print("Product not found.")
                continue

            pname = matching_products[0]
            total_price, lost_free = process_sale_item(products, pname, items, total_price)
            pending_free_items += lost_free
            
        # Distribute any remaining free item from offer
        if pending_free_items > 0:
            print("\nDistributing %d pending free item(s)..." % pending_free_items)
            for name in products:
                if pending_free_items == 0:
                    break
                stock = products[name]["stock"]
                if stock > 0:
                    give = pending_free_items if stock >= pending_free_items else stock
                    products[name]["stock"] = stock - give
                    items.append({"product": name + " (free)", "quantity": give, "price": 0})
                    print("Gave %d free %s" % (give, name))
                    pending_free_items -= give
                    
        # Save and print bill if item sold
        if len(items) > 0:
            print_bill("sale", customer, items, total_price)
            save_bill("sale", customer, items, total_price)
            save_products(products)
            print("Sale complete.")
    except KeyboardInterrupt:
        print("\nSale operation cancelled.")

# Repeatdly ask for valid admin name
def get_admin_name():
    while True:
        try:
            admin = input("Enter admin name: ")
            if validate_name(admin):
                return admin
            print("Invalid admin name. Only letters and spaces allowed.")
        except KeyboardInterrupt:
            raise

# Repeatedly ask for valid purchase quantity and the price
def get_purchase_details():
    while True:
        try:
            qty = int(input("Enter quantity: "))
            price = float(input("Enter cost price: "))
            if qty > 0 and price > 0:
                return qty, price
            print("Quantity and price must be positive.")
        except ValueError:
            print("Invalid quantity or price. Please enter numbers.")

# Handle logic for purchase one product either new or existing
def process_purchase_item(products, pname, items, total_sum):
    try:
        if pname in products:
            print("Product already exists. Updating existing stock and cost price.")
            qty, price = get_purchase_details()

            products[pname]["stock"] += qty
            products[pname]["cost_price"] = price

            total = qty * price
            items.append({"product": pname, "quantity": qty, "price": total})
            total_sum += total
            print("%s updated. New stock: %d" % (pname, products[pname]['stock']))
        else:
            # New product entry 
            brand = input("Enter brand: ")
            origin = input("Enter origin: ")
            qty, price = get_purchase_details()

            products[pname] = {
                "brand": brand,
                "stock": qty,
                "cost_price": price,
                "origin": origin
            }

            total = qty * price
            items.append({"product": pname, "quantity": qty, "price": total})
            total_sum += total
            print("%s added to inventory." % pname)
        return total_sum
    except Exception as e:
        print("Error processing purchase: " + str(e))
        return total_sum

# Handle complete purchase operation
def purchase_products(products):
    try:
        admin = get_admin_name()
        items = []
        total_sum = 0

        while True:
            display_products(products)
            pname = input("Enter product to purchase (or 'done'): ")
            if pname.lower() == "done":
                break

            # Match exist product or accept new name
            matching_products = []
            normalized_input = pname.lower().replace(" ", "")
            for name in products:
                if name.lower().replace(" ", "") == normalized_input:
                    matching_products.append(name)

            if len(matching_products) > 0:
                pname = matching_products[0]
            else:
                pname = input("New product. Enter exact product name: ")

            total_sum = process_purchase_item(products, pname, items, total_sum)

        # Save and print bill if item purchased
        if len(items) > 0:
            print_bill("purchase", admin, items, total_sum)
            save_bill("purchase", admin, items, total_sum)
            save_products(products)
            print("Purchase recorded.")
    except KeyboardInterrupt:
        print("\nPurchase operation cancelled.")
