def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        discounted_amount = price * (discount_percent / 100)
        final_price = price - discounted_amount
        return final_price
    else:
        return price
    
price = float(input("Enter the original price: "))
discount = float(input("Enter the discount percentage: "))

final_price = calculate_discount(price, discount)

print("The final price is:", final_price)
    
