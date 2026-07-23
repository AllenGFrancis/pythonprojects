foods = []
prices = []
total = 0

while True:
    food = input("Enter a food to buy (q to quit): ")
    if food.lower() == 'q':
        break
    else:
        price = float(input(f"Enter the price of a {food}: $"))
        foods.append(food)
        prices.append(price)
print("Your cart".center(20,"-"))

for food in foods:
    print(food , end=" ")
print("")
for i in prices:
    total += i
print(f"Your total is: ${total:02}")