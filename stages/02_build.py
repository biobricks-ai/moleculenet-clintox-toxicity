import pandas as pd
import os
import gzip

input_path = "download/clintox.csv.gz"
output_dir = "brick"
os.makedirs(output_dir, exist_ok=True)
output_path = os.path.join(output_dir, "data.parquet")

print(f"Reading {input_path}...")
df = pd.read_csv(input_path, compression='gzip')

print(f"Data shape: {df.shape}")
print(f"Columns: {df.columns.tolist()}")

# Ensure SMILES column exists and is named appropriately
# Usually MoleculeNet datasets have 'smiles' column. 
# If it's different, I might need to rename it, but let's check.
# If 'smiles' isn't there but something like 'SMILES' or 'mol' is, I'll standardize to 'smiles'.

cols = df.columns.tolist()
smiles_col = None
for c in cols:
    if c.lower() == 'smiles':
        smiles_col = c
        break

if smiles_col:
    if smiles_col != 'smiles':
        df.rename(columns={smiles_col: 'smiles'}, inplace=True)
else:
    print("Warning: No SMILES column found via simple case-insensitive search.")

print(f"Writing to {output_path}...")
df.to_parquet(output_path, index=False)
print("Build complete.")
