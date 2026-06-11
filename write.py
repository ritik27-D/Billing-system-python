# Import the datatime module to get current date and time
import datetime

# Function to save all product data from to text file
def save_products(products, file_path="products.txt"):
    try:
        # Open the file in write mode
        with open(file_path, "w") as file:
            # Loop through each part in dictionary
            for name in products:
                details = products[name]
                # Create line with product information separate by commas
                line = name + ", " + details['brand'] + ", " + str(details['stock']) + ", " + str(details['cost_price']) + ", " + details['origin'] + "\n"
                file.write(line) # Write the line to file
    except Exception as error:
        # Print error if something goew wrong
        print("Error saving products: " + str(error))

# Function to save bill (for buy or sell) to text file
def save_bill(bill_type, person_name, items_list, total_price):
    # Create timestamp to make filename unique
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    # Create filename using bill type person name and timestamp
    filename = bill_type + "_bill_" + person_name + "_" + timestamp + ".txt"
    try:
        # Open the file write mode
        with open(filename, "w") as file:
            # Write header of bill
            file.write("--- " + bill_type.upper() + " BILL ---\n")
            file.write("Name     : " + person_name + "\n")
            file.write("DateTime : " + timestamp + "\n")
            file.write("------------------------------\n")
            # Write each item in bill
            for item in items_list:
                line = item['product'] + " - Qty: " + str(item['quantity']) + " - Rs. " + str(round(item['price'], 2)) + "\n"
                file.write(line)
            file.write("------------------------------\n")
            # Write the total price
            file.write("Total    : Rs. " + str(round(total_price, 2)) + "\n")
            #Print sucess meassage
        print(bill_type.capitalize() + " bill saved as: " + filename)
    except Exception as error:
        # Print error if bill fails ro write
        print("Error writing bill: " + str(error))
