import pandas as pd
import numpy as np

data = {
    "Names": ["Pushkar", "Rahul", "Mohit", "Badal", "Priya", "Aman", "Rohit", "Mina"],
    "Marks": [99, 34, 67, 83, 23, 55, 45, 75]
}

df = pd.DataFrame(data)

# Each key becomes a column

# print(df)
# print(df.head())
# print(df.tail())
# print(df.describe())
# print(df["Marks"])
# print(df["Names"])
# print(df[["Marks", "Names"]])


# Another example
products = {
    "Product": ["Laptop", "Mouse", "Keyboard", "Headphones"],
    "Price": [55000, 799, 1499, 2499],
    "Stock": [15, 50, 30, 25]
}

products_data = pd.DataFrame(products)

# print(products_data)


# Using with Lists
bio = [
    ["Rahul", 25],
    ["Priya", 28],
    ["Aman", 22]
]

bio_data = pd.DataFrame(bio, columns=["Names", "Age"])

# print(bio_data)


# Using with Numpy
emp_data = {
    "Employee": ["Rahul", "Priya", "Aman", "Neha"],
    "Salary": [30000, 45000, 25000, 50000]
}

new_emp_data = pd.DataFrame(emp_data)

# Calculate average salary using NumPy
average_salary = np.mean(new_emp_data["Salary"])

# print(average_salary) 

# Adding new column with increased salary
new_emp_data["New Salary"] = np.array(new_emp_data["Salary"]) * 1.10

# print(new_emp_data)