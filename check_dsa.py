import pandas as pd
df = pd.read_excel(r"e:\Placement Cell\backend\data\DS-A Placement Information (1).xlsx", skiprows=1)
print(df.columns.tolist())
print(df.head())
