menu = {"pizza":3.00,
        "nachos":4.50,
        "popcorn":6.00,
        "fries":2.50,
        "chips":1.00,
        "pretzel":3.50,
        "soda":1.00,
        "sandwich":5.45}

cart =[]
total = 0

print("Menu".center(20,"-"))
for key,value in menu.items():
    print(f"{key:10}: ${value:.2f}")
print("".center(20,"-"))

while True:
    food = input("Select an Item (q to quit): ")

    if food.lower() == 'q':
        break
    elif menu.get(food) is not None:
        cart.append(food)
print("Your Order".center(20,"-"))
for food in cart:
    total = total + menu.get(food)
    print(food,end=" ")

print()
print("Your Bill".center(20,"*"))
for item in cart:
    print(f"{item} : {menu.get(item)}")
print(f"Total is: {total:.2f}")
print()
print("Thank You Come Again".center(30,"-"))