import pandas as pd
import os

# grab the CBD data file
input_file = "CBD_bioactivity.csv"
df = pd.read_csv(input_file)

# clean up the target names - just keep the part before the dash
if "Target_Name" in df.columns:
    df["Target_Name"] = df["Target_Name"].astype(str).str.split(" - ").str[0]
else:
    raise ValueError("Target_Name column not found in the input file.")

# get rid of those annoying NaN values
df = df.fillna("")
df = df.replace("nan", "")

# make sure the UCdata folder exists
output_dir = "UCdata"
os.makedirs(output_dir, exist_ok=True)

# save the cleaned up version
output_file = os.path.join(output_dir, "new_cbd_bioactivity.csv")
df.to_csv(output_file, index=False)

print(f"Cleaned file saved to {output_file}") 