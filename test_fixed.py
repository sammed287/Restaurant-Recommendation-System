import pandas as pd

# Test the fixed CSV
df = pd.read_csv('restaurant1_fixed.csv')
print('Column names:')
print(df.columns.tolist())
print('\nFirst few rows:')
print(df.head())
print('\nShape:', df.shape)

# Test searching for Hotel Sai Deluxe
print('\nTesting search for Hotel Sai Deluxe:')
matching = df[df['name'] == 'Hotel Sai Deluxe']
print(f'Found {len(matching)} matches')
if len(matching) > 0:
    print('Restaurant details:')
    print(matching.iloc[0])

# Test with strip
print('\nTesting with strip:')
df['name_stripped'] = df['name'].str.strip()
matching_stripped = df[df['name_stripped'] == 'Hotel Sai Deluxe']
print(f'Found {len(matching_stripped)} matches with strip')
