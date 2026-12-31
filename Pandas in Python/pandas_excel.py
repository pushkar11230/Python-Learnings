import pandas as pd

df = pd.read_excel('Pandas in Python/Random Data Generator.xlsx', sheet_name='Marks')

# print(df)

# Printing sheet names
# print(pd.ExcelFile('Pandas in Python/Random Data Generator.xlsx').sheet_names)

# Selecting with sheet index number
print(pd.read_excel('Pandas in Python/Random Data Generator.xlsx', sheet_name=1))

