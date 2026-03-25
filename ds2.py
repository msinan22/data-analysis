import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df=pd.read_csv('population-with-un-projections.csv')
print(df.head())

print("\n---    DATA INFO  ---")
df.info()# to check structre

print("\n---MISSING VALUES---")
print(df.isnull().sum()) #check miss values

print("\n--- STATISTICAL SUMMARY ---")
print(df.describe())# see numbers

# Rename the 4th column (index 3) to 'Population' regardless of its long name
df.columns.values[3] = 'Population'

df.dropna(subset=['Population'], inplace=True)

# Filter for china
china_df = df[df['Entity'] == 'China']

print("\n--- DATA IS NOW CLEAN ---")
print(china_df.head())

plt.figure(figsize=(10, 6))
sns.lineplot(x='Year', y='Population', data=china_df)
plt.title('Population Growth Projection - China')
plt.xlabel('Year')
plt.ylabel('Population (Billions)')
plt.grid(True)
plt.show()

# Calculate the year-on-year change in population
china_df = china_df.copy() # Avoids a common pandas warning
china_df['Growth_Amount'] = china_df['Population'].diff()

# Find the year with the highest growth
peak_growth_year = china_df.loc[china_df['Growth_Amount'].idxmax()]

print(f"\n--- INSIGHT ---")
print(f"The year with the highest projected population jump is: {int(peak_growth_year['Year'])}")
print(f"Increase that year: {peak_growth_year['Growth_Amount']:,.0f} people")


#exporting
china_df.to_csv('china_population_projections.csv', index=False)
print("\nSuccess! Cleaned data saved to 'china_population_projections.csv'")