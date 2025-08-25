import pandas as pd

df = pd.read_csv("gsma.csv")

df.columns = df.columns.str.strip()

slice1 = df[df['Product']=='Laptop']

print(slice1)   

dice = df[(df['Product'] == 'Mobile') & (df['Region'] == 'India')]

print(dice)

df['Total'] = df[['Q1', 'Q2', 'Q3', 'Q4']].sum(axis=1)

rollupproduct = df.groupby('Product')['Total'].sum().reset_index()

for index, row in rollupproduct.iterrows():
    print(f"Total sales for {row['Product']}: {row['Total']}")

drilldown = df.groupby(['Product', 'Region'])['Total'].sum().reset_index()

for index, row in drilldown.iterrows():
    print(f"Total sales for {row['Product']} in {row['Region']}: {row['Total']}")

pivot = df.pivot_table(index='Product' , values = ['Q1', 'Q2', 'Q3', 'Q4'], aggfunc='sum')

print(pivot)