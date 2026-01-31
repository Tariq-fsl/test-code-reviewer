def calculate_price(items):
    total = 0
    for item in items:
        total = total + item['price']
    return total

user_input = input("Enter data: ")
eval(user_input)
