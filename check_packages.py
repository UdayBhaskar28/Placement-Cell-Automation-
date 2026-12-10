import pandas as pd
df = pd.read_excel(r"e:\Placement Cell\backend\data\Placed students list-DS-B(2025).xlsx")
print(df['PACKAGE'].describe())
print("\nUnique packages:")
print(df['PACKAGE'].unique())
