# Function to load product from text file
def load_products(file_path="products.txt"):
    # Create an empty dictionary to store different products
    products = {}
    try:
        # Open the file for reading 
        file = open(file_path, 'r')
        for line in file:
            # Remove newline character at thw end 
            line = line.replace('\n', '')
            parts = line.split(', ')
            # Check if there are exactly 5 parts
            if len(parts) == 5:
                name = parts[0]
                brand = parts[1]
                stock = int(parts[2])
                cost_price = float(parts[3])
                origin = parts[4].replace("\n", '')

                # Store product detail in the dictionary using name as key
                products[name] = {
                    'brand': brand,
                    'stock': stock,
                    'cost_price': cost_price,
                    'origin': origin
                }
         # Close the file after reading       
        file.close()
    except FileNotFoundError:
        # If file not found, show message and continue with empty products
        print("Product file not found. Starting with empty inventory.")
    except Exception as e:
        # Handle any error and print 
        print("Error loading products: " + str(e))
    return products

# Custom function to split a string based on given delimiter
def manual_split(string, delimiter):
    result = []
    temp = ""
    index = 0
    while index < len(string):
        # If the next part matches the delimiter
        if string[index:index+len(delimiter)] == delimiter:
            # Add the collect part of result list
            result.append(temp)
            temp = ""
            index += len(delimiter)
        else:
            temp += string[index]
            index += 1

    #Add the last part after the loop end       
    result.append(temp)
    # Return the list of split part
    return result
