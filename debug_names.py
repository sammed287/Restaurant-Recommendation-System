import pandas as pd
import os

script_dir = os.path.dirname(os.path.abspath(__file__))
csv_path = os.path.join(script_dir, 'restaurant1.csv')
df = pd.read_csv(csv_path)

print('First few restaurant names (with repr to show spaces):')
for i, name in enumerate(df['name'].head(5)):
    print(f'{i}: {repr(name)}')

print('\nLooking for Hotel Sai Deluxe:')
matching = df[df['name'].str.contains('Hotel Sai Deluxe', case=False, na=False)]
print('Matches found:')
for idx, row in matching.iterrows():
    print(f'{idx}: {repr(row["name"])}')

print('\nExact match test:')
exact_match = df[df['name'] == 'Hotel Sai Deluxe']
print(f'Exact matches for "Hotel Sai Deluxe": {len(exact_match)}')

print('\nTrying with strip:')
df['name_stripped'] = df['name'].str.strip()
exact_match_stripped = df[df['name_stripped'] == 'Hotel Sai Deluxe']
print(f'Exact matches after strip: {len(exact_match_stripped)}')
