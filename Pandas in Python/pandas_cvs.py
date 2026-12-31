import pandas as pd
import os

df = pd.read_csv('Pandas in Python/data.csv')

print(df)

# All delivered orders
delivered_orders = df[df['order_status'] == 'Delivered']

# print(delivered_orders)

# Delivered orders from Bangalore

# print(df[(df['order_status'] == 'Delivered') & (df['city'] == 'Bangalore')])

# For readability
# print(
#     df[
#         (df['order_status'] == 'Delivered')
#         &
#         (df['city'] == 'Bangalore')
#     ]
# )


# Handling missing or broken data while reading
# print(pd.read_csv('Pandas in Python/data.csv', na_values=['Missing']))


# Setting column data types while reading
# print(
#     pd.read_csv('Pandas in Python/data.csv', dtype = {'price':float, 'quantity': int}) 
# )
