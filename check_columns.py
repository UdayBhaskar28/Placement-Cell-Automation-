import pandas as pd
import os

data_dir = r"e:\Placement Cell\backend\data"
files = [f for f in os.listdir(data_dir) if f.endswith(('.xlsx', '.csv'))]

for file in files:
    path = os.path.join(data_dir, file)
    print(f"\nColumns in {file}:")
    try:
        if file.endswith('.xlsx'):
            df = pd.read_excel(path, nrows=0)
        else:
            df = pd.read_csv(path, nrows=0)
        print(df.columns.tolist())
    except Exception as e:
        print(f"Error: {e}")
