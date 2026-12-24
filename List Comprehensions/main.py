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


