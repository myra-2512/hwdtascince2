import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df_matches = pd.read_csv('matches.csv')
df_deliveries = pd.read_csv('deliveries.csv')

print(f"Null values in {df_matches}:\n", df_matches.isnull().sum())
   
plt.figure(figsize=(10, 6))
sns.heatmap(df_matches.isnull(), yticklabels=False, cbar=False, cmap='viridis')
plt.title(f"Null Values Heatmap: {df_matches}")
plt.show()

df_cleaned = df_matches.dropna()

unwanted_cols = ['umpire3'] 
df_cleaned = df_cleaned.drop(columns=[col for col in unwanted_cols if col in df_cleaned.columns])
    
print(f"Shape after cleaning {df_matches}: {df_cleaned.shape}\n")


print(f"Null values in {df_deliveries}:\n", df_deliveries.isnull().sum())
   
plt.figure(figsize=(10, 6))
sns.heatmap(df_deliveries.isnull(), yticklabels=False, cbar=False, cmap='viridis')
plt.title(f"Null Values Heatmap: {df_deliveries}")
plt.show()

df_cleaned = df_deliveries.dropna()

unwanted_cols = ['umpire3'] 
df_cleaned = df_cleaned.drop(columns=[col for col in unwanted_cols if col in df_cleaned.columns])
    
print(f"Shape after cleaning {df_deliveries}: {df_cleaned.shape}\n")