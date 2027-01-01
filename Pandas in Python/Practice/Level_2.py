import pandas as pd

data = {
    "Product": ["Laptop", "Mouse", "Keyboard", "Monitor", "Headphones", "Laptop", "Mouse", "Monitor", "Keyboard", "Headphones"],

    "Category": ["Electronics", "Accessories", "Accessories", "Electronics", "Accessories", "Electronics", "Accessories", "Electronics", "Accessories", "Accessories"],

    "Price": [55000, 799, 1499, 12000, 2499, 60000, 899, 15000, 1799, 2999],

    "Quantity": [5, 20, 15, 8, 12, 3, 25, 6, 10, 18],

    "Rating": [4.5, 4.2, 4.0, 4.7, 4.3, 4.8, 4.1, 4.6, 3.9, 4.4]
}

df = pd.DataFrame(data)

# Exercise 1 – Sorting data
# 1. Sort all products by Price (lowest to highest).
# print(df.sort_values(by='Price'))

# 2. Sort all products by Price (highest to lowest).
# print(df.sort_values(by='Price', ascending=False))

# 3. Sort all products by Rating (highest to lowest).
# print(df.sort_values(by='Rating', ascending=False))

# 4. Sort all products by Quantity (lowest to highest).
# print(df.sort_values(by='Quantity'))

# 5. Sort products by Category alphabetically, and within each category, sort by Price from highest to lowest.
# print(df.sort_values(by=['Category', 'Price'], ascending=[True, False]))


# Exercise 2 – Adding new columns
# 1. Create a new column called Total Value, multiplying Price by Quantity.
df['Total Value'] = df['Price'] * df['Quantity']

# 2. Create a column called Discounted Price, applying a 10% discount to the original Price.
df['Discounted Price'] = df["Price"] * 10/100

# 3. Create a column called Rating Status:
# - Rating 4.5 or above → "Excellent"
# - Rating below 4.5 → "Good"

df.loc[df["Rating"] >= 4.5, 'Rating Status'] = 'Excellent'
df.loc[df["Rating"] < 4.5, 'Rating Status'] = 'Good'

# print(df)



# Exercise 3 – Modifying existing columns
# 1. Increase the price of every product by 10%.
df['Price'] += df['Price'] * 10/100

# 2. Reduce the quantity of every product by 2.
df['Quantity'] -= 2

# 3. Change the category of all products with a price greater than ₹10,000 to "Premium".
df.loc[df['Price'] > 10000, 'Category'] = 'Premium'

# 4. Increase the rating of all products with a rating below 4.2 by 0.2.
df.loc[df['Rating'] < 4.2, 'Rating'] += 0.2

# print(df)



# Next: Exercise 4 – Deleting columns
# 1. Delete the Rating Status column.

# print(df.drop(columns=['Rating Status']))

# This returns a DataFrame without that column, but doesn't modify the original DataFrame by default.


df.drop(columns=["Rating Status"], inplace=True)

# 2. Delete the Discounted Price and Total Value columns together.
df.drop(columns=["Total Value", "Discounted Price"], inplace=True)

# 3. Delete the Category column.
df.drop(columns=["Category"], inplace=True)


# print(df)



# Exercise 5 – Renaming columns
# 1. Rename Product to Product Name.
print(df.rename(columns={'Product' : 'Product Name'}))

# 2. Rename Price to Selling Price.
print(df.rename(columns={'Price' : 'Selling Price'}))

# 3. Rename both Quantity to Stock and Rating to Customer Rating in a single command.
print(df.rename(columns={
    'Quantity' : 'Stock',
    'Rating' : 'Customer Rating'
}))

