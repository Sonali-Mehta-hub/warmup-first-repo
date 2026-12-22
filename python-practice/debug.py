def calculate_total(price, quantity):
    total = price * quantity
    discount = 100
    final_amount = total - discount

    return final_amount


price = 500
quantity = 3

answer = calculate_total(price, quantity)

print("Final Amount:", answer)