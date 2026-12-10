import pandas as pd
import os

data_dir = r"e:\Placement Cell\backend\data"
files = [f for f in os.listdir(data_dir) if f.endswith(('.xlsx', '.csv'))]

companies_above_6 = set()

for file in files:
    path = os.path.join(data_dir, file)
    print(f"Checking {file}...")
    try:
        if file.endswith('.xlsx'):
            df = pd.read_excel(path)
        else:
            df = pd.read_csv(path)
        
        # Look for columns that might contain package info
        package_cols = [col for col in df.columns if 'package' in col.lower() or 'ctc' in col.lower() or 'lpa' in col.lower()]
        company_cols = [col for col in df.columns if 'company' in col.lower() or 'name' in col.lower()]
        
        if package_cols and company_cols:
            p_col = package_cols[0]
            c_col = company_cols[0]
            
            # Clean package column - some might be strings like "6 LPA"
            df[p_col] = pd.to_numeric(df[p_col].astype(str).str.replace(r'[^0-9.]', '', regex=True), errors='coerce')
            
            above_6 = df[df[p_col] > 6]
            for company in above_6[c_col].unique():
                companies_above_6.add(str(company).strip())
                
    except Exception as e:
        print(f"Error reading {file}: {e}")

print(f"\nCompanies with package > 6 LPA: {len(companies_above_6)}")
for c in sorted(companies_above_6):
    print(f"- {c}")
