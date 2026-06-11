# main.py

#Import of necessary function from other Python files
from read import load_products
from operations import display_products, sell_products, purchase_products

# Function to display main menu options
def show_menu():
    print("\n===== WeCare Wholesale System =====")
    print("1. Display Products")
    print("2. Sell Product")
    print("3. Buy Product ")
    print("4. Exit")

# Function get user choice with proper validation
def get_user_choice():
    while True:
        try:
            choice = input("Enter your choice (1-4): ")
            if choice in ['1', '2', '3', '4']:
                return choice # Return valid choice
            print("Invalid choice. Please enter a number from 1 to 4.")
        except KeyboardInterrupt:
            print("\nOperation cancelled by user.")
            return '4'

# Main function that run the program
def main():
    # Load product from the file
    products = load_products()
    
    while True:
        # Display the main menu
        show_menu()
        choice = get_user_choice() # Get user's choice
        
        if choice == '1':
            display_products(products)
        elif choice == '2':
            display_products(products)
            sell_products(products)
        elif choice == '3':
            display_products(products)
            purchase_products(products)
        elif choice == '4':
            # Exit the program
            print("Thank you! Please visit us again.")
            break

#This is start of program
if __name__ == "__main__":
    main()
