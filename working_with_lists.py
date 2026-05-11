pizza = ['pepperoni', 'sausage', 'bacon', 'pineapple']
for item in pizza:

    print(f"I like {item} on my pizza.")
print("I really love pizza!")

print("---------------------------------------")

animals = ['dog', 'cat', 'hamster']
for animal in animals:
    
    print(f"A {animal} would make a nice pet.")
print("Any of these animals would make a great pet!")

print("---------------------------------------")

numbers = list(range(1, 6))
for num in numbers:
    print(num)

print("---------------------------------------")

# Squared Root of numbers

squared = []
for num in range(1, 11):
    square = num ** 2
    squared.append(square)
print(squared)
    
print("---------------------------------------")

# List Slicing 

players = ['charles', 'daniel', 'erica', 'fred', 'cody']
print(players[0:3])
print(players[1:4])
print(players[:4])
print(players[2:])
print(players[4:2:-1])
print(players[-3:])

# Looping through a slice

print("Here are the first three players on my team:")
for player in players[:3]:
    print(player.title())

# Copying a list

my_foods = ['pizza', 'falafel', 'carrot cake']
friend_foods = my_foods[:]
print("My favorite foods are:")
print(my_foods)

print("\nMy friend's favorite foods are:")
print(friend_foods)

my_foods.append('cannoli')
friend_foods.append('ice cream')
print("\nMy favorite foods are:")
print(my_foods)
print("\nMy friend's favorite foods are:")
print(friend_foods) 

# Tuples

dimentions = (2016, 1080, 24)
print(dimentions[0])
print(dimentions[1])
print(dimentions[2])
for dimension in dimentions:
    if dimension == 2016:
        print(f"Width: {dimension}")
    elif dimension == 1080:
        print(f"Height: {dimension}")
    else:
        print(f"Depth: {dimension}")

def change_dimentions(dimentions):
    dimentions = (1280, 720, 16)
    return dimentions

print(change_dimentions(dimentions))

print(sum(dimentions))

# Sorting a list permanently with sort()

cars = ['bmw', 'audi', 'toyota', 'subaru']
cars.sort()
print(cars)     

