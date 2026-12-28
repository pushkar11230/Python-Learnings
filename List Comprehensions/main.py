# List comprehension means building a new list from an existing list.

numbers = [1, 2, 3, 4, 5, 6]
squared = []

for i in numbers:
    squared.append(i*i)

print(squared)


# Easy way
squares = [i*i for i in numbers]
print(squares)


# Filter even numbers
even = [n for n in numbers if n % 2 == 0]

# for n in numbers:
#     if n % 2 == 0:
#         even.append(n)

print(even)

# When to use the easy way ->
# Use only: If you want to shorten the code
# Don't use: If you don't want to compromise the readablility of the code



# Transform data
names = ['  PushkaR', 'mohIt ', 'RAHUL']
cleaned_data = [i.strip().lower() for i in names]

print(cleaned_data)


# Dictionary comprehensions

items = ["apple", "banana", "cherry"]
prices = [0.5, 0.2, 0.3]

dict_1 = {item:price for item, price in zip(items, prices)}
print(dict_1)

dict_2 = {items[i]:prices[i] for i in range(len(items))}
print(dict_2)


scores = {"math" : 80, "science" : 90, "english" : 65, "hindi" : 79}

passed = {k:v for k, v in scores.items() if v >= 80}

# passed = {}
# for k, v in scores.items():
#     if v >= 80:
#         passed.update({k:v})

print(passed)


# Set comprehensions
# Set comprehensions removes duplicates automatically 
values = [1, 2, 2, 3, 3, 4, 5, 5]

unique_squares = {x * x for x in values}

print(unique_squares)


# Nested Comprehensions 

# pairs = [(x, y) for x in [1, 2] for y in [3, 4]]

pairs = []
for x in (1, 2):
    for y in (3, 4):
        pairs.append((x, y))

print(pairs)


'''
---> When NOT to use comprehensions

-logic becomes hard to read
-there are multiple side effects
-debugging becomes difficult

Readablility matters more than clever code
'''
