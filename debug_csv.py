import pandas as pd

df = pd.read_csv('restaurant1.csv')
print('Column names:')
print(df.columns.tolist())
print('\nFirst few rows:')
print(df.head())
print('\nShape:', df.shape)
