import pandas as pd

# Creating a DataFrame of ecommerce orders
df = pd.DataFrame({
    'order_id': [1, 2, 3, 4, 5],
    'customer_name': ['Alice', 'Bob', 'Charlie', 'David', 'Eva'],
    'order_status': ['Delivered', 'Pending', 'Delivered', 'Cancelled', 'Delivered'],
    'order_date': ['2023-01-01', '2023-01-02', '2023-01-03', '2023-01-04', '2023-01-05'],
    'city': ['New York', 'Los Angeles', 'Chicago', 'Houston', 'Phoenix'],
    'price': [100.0, 200.0, 150.0, 300.0, 250.0],
    'quantity': [1, 2, 1, 3, 2]
})

# print(df)

# Writing the DataFrame to a CSV file
# df.to_csv('Pandas in Python/data_to_csv.csv', index=False)

# Writing the DataFrame to a excel file
# df.to_excel('Pandas in Python/data_to_excel.xlsx', index=False)


# Creating a DataFrame of products
df2 = pd.DataFrame({
    'product_id': [101, 102, 103, 104, 105],
    'product_name': ['Laptop', 'Smartphone', 'Tablet', 'Headphones', 'Smartwatch'],
    'category': ['Electronics', 'Electronics', 'Electronics', 'Accessories', 'Accessories'],
    'price': [1000.0, 800.0, 500.0, 150.0, 200.0],
    'stock_quantity': [50, 100, 75, 200, 150]
})


# Writing multiple DataFrames to a single Excel file with different sheets
# with pd.ExcelWriter('Pandas in Python/multiple_sheets.xlsx') as writer:
#     df.to_excel(writer, sheet_name='Orders', index=False)
#     df2.to_excel(writer, sheet_name='Products', index=False)
# Here writer is simply a variable name.



# Writing multiple CSV files to a single Excel file with different sheets
d1 = pd.read_csv('Pandas in Python/data_to_csv.csv')
d2 = pd.read_csv('Pandas in Python/data.csv')

# with pd.ExcelWriter('Pandas in Python/multiple_csv.xlsx') as writer:
#     d1.to_excel(writer, sheet_name='Sheet1', index=False)
#     d2.to_excel(writer, sheet_name='Sheet2', index=False)


# Creating a DataFrame of students
df3 = pd.DataFrame({
    'student_id': [1, 2, 3, 4, 5],
    'student_name': ['John', 'Emma', 'Michael', 'Sophia', 'William'],
    'age': [20, 21, 22, 23, 24]
})

# Converting the DataFrame to a csv file
# df3.to_csv('Pandas in Python/students.csv', index=False)

# Appending data to an existing CSV file
df3.to_csv('Pandas in Python/students.csv', mode="a", header=False, index=False)
# We can add multiple rows of data to the existing CSV file by using the append mode. The header=False parameter ensures that the column names are not written again when appending data.