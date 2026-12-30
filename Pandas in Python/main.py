# Selecting, Filtering & Data Cleaning with Pandas

import pandas as pd

df = pd.DataFrame({
    "product name": [" iPhone 14 ", "Samsung Galaxy", " OnePlus 11", "Pixel 7 ", None] * 200,
    "price": ["499", "799", "1,199", "899", None] * 200,
    "category": ["Mobile", " mobile ", "ELECTRONICS", "Electronics ", None] * 200,
    "rating": [5, 4, None, 3, 2] * 200,
    "reviews": [1200, 3400, 560, 780, 150] * 200,
    "in_stock": ["Yes", "No", "yes ", " no", None] * 200,
    "launch_year": ["2023", "2022", "2021", "2020", None] * 200
})


# Cleaning the data.
# Making the 'in_stock' and 'category' data all the same by lowercasing and removing the unwanted spaces

df['in_stock'] = df['in_stock'].str.strip().str.title()
df['category'] = df['category'].str.strip().str.title()

df["price"] = df["price"].str.replace(",", "")
df["price"] = pd.to_numeric(df["price"], errors="coerce")

df['product name'] = df['product name'].str.strip()

# Filling the none values
df['rating'] = df['rating'].fillna(df["rating"].mean())
df['product name'] = df['product name'].fillna('iQOO 15')

# print(df)


# Filtering the data

# print(df[["price", "reviews", "in_stock"]])

# print(df[df['in_stock'] == 'Yes'])

# print(df[df['category'] == 'Mobile'])

# print(df[df['reviews'] > 700])

# print(df[df['price'] > 700])

# print(df[(df['reviews'] > 700) & (df['in_stock'] == 'yes')])

# print(df.isna())

# print(df.isna().sum())

# print(df.dropna())

print(df.dtypes)
