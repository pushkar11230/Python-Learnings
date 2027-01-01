import pandas as pd

data = {
    "Product": ["Laptop", "Mouse", "Keyboard", "Monitor", "Headphones", "Laptop", "Mouse", "Monitor", "Keyboard", "Headphones"],

    "Category": ["Electronics", "Accessories", "Accessories", "Electronics", "Accessories", "Electronics", "Accessories", "Electronics", "Accessories", "Accessories"],

    "Price": [55000, 799, 1499, 12000, 2499, 60000, 899, 15000, 1799, 2999],

    "Quantity": [5, 20, 15, 8, 12, 3, 25, 6, 10, 18],

    "Rating": [4.5, 4.2, 4.0, 4.7, 4.3, 4.8, 4.1, 4.6, 3.9, 4.4]
}

df = pd.DataFrame(data)

# Exercise 1 – Basic inspection
# 1. Display the entire DataFrame
# print(df)

# 2. Display the first 5 rows
# print(df.head())

# 3. Display the last 3 rows
# print(df.tail())

# 4. Find the number of rows and columns
# print(df.shape)

# 5. Display the column names
# print(df.columns)

# 6. Check the data types of each column
# print(df.dtypes)

# 7. Get the statistical summary of the numerical columns
# print(df.describe())

# 8. Get a compact overview of the DataFrame
# print(df.info())



# Exercise 2 – Selecting data
# 1. Display only the Product column.
# print(df['Product'])

# 2. Display the Product and Price columns together.
# print(df[['Product', 'Price']])

# 3. Display the first 5 rows, but only the Product and Rating columns.
# print(df[['Product', 'Rating']].head())



# Exercise 3 – Filtering data
# 1. Find all products with a price greater than ₹2,000.
print(df[df['Price'] > 2000])

# 2. Find all products with a rating above 4.5.
print(df[df['Rating'] > 4.5])

# 3. Find all products belonging to the Electronics category.
print(df[df['Category'] == 'Electronics'])

# 4. Find all products with a quantity less than 10.
print(df[df['Quantity'] < 10])

# 5. Find all Electronics products with a price greater than ₹10,000.
print(df[(df['Category'] == 'Electronics') & (df['Price'] > 10000)])

