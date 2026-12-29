def add_item(item):
    item.append(10)
    print(item)

data = [1, 2, 3]

# add_item(data)
add_item(data.copy())

print(data)

