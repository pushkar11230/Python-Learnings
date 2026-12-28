# Generators -
# Execute when necessary.
# Most Important - Saves Memory


def complex_calc(i):
    # Some complex calculations
    return i * i

def get_numbers():
    for i in range(10):
        yield complex_calc(i)

a = get_numbers()

next(a)
next(a)
next(a)
print(next(a))
print(next(a))


def get_value():
    for i in range(5000000):
        yield i


value = get_value()

for i in range(45000):
    next(value)

print(next(value)) # 45000


# Create generators using ()

numbers = (i for i in range(100))

print(next(numbers))
print(next(numbers))
print(next(numbers))

for n in range(56):
    next(numbers)

print(next(numbers)) # prints 59 because we already printed the numbers 3 times before