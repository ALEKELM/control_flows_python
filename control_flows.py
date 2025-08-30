calculate_discount = lambda price, discount_percent = 0: round(price - (price * ( discount_percent / 100))) if discount_percent >= 20 else "(No discount applied) %d"% price        

def result():
    try:
        print(f"The final price is: {calculate_discount(int(input('Enter the original price: ')), int(input('Enter the discount: ') or "0"))}$")
    except ValueError:
        print("Please, only enter numbers")
                    
def main():
    while True:
        print("Welcome to Discount Calculator")
        result()
        verify=input("Enter x to exit, any letter to continue: ")
        if verify == "x":
            break
        
main()
                         