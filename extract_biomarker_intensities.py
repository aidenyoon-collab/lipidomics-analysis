import pandas as pd

# file names we'll be working with
biomarker_file = "Potential Lipid Biomarkers.csv"
full_dataset_file = "ST003196_combined_abbreviations_only.csv"
output_file = "Potential_Lipid_Biomarker_Intensities.csv"

# map the old column names to the new ones
COLUMN_MAP = {
    "HL60_1": "HL60_CBD2",
    "HL60_2": "HL60_CBD3",
    "HL60_3": "HL60_CBD4",
    "HL60_4": "HL60_CBD5",
    "HL60_5": "HL60_CTR1",
    "HL60_6": "HL60_CTR2",
    "HL60_7": "HL60_CTR3",
    "HL60_8": "HL60_CTR5",
}

# read in the list of biomarkers we're interested in
biomarkers = pd.read_csv(biomarker_file)
if "LIPID_ABBREVIATION" not in biomarkers.columns:
    biomarkers.columns = ["LIPID_ABBREVIATION"]

# read in the full dataset
full = pd.read_csv(full_dataset_file)

# rename the columns to match what we want
full = full.rename(columns={"Lipid": "LIPID_ABBREVIATION", **COLUMN_MAP})

# the sample columns we want to extract
SAMPLE_COLS = list(COLUMN_MAP.values())

# merge the biomarker list with the full dataset to get their intensities
result = pd.merge(
    biomarkers[["LIPID_ABBREVIATION"]],
    full[["LIPID_ABBREVIATION"] + SAMPLE_COLS],
    on="LIPID_ABBREVIATION",
    how="left"
)

# fill in any missing values with "not found"
result = result.fillna("not found")

# save the results
result.to_csv(output_file, index=False)
print(f"Saved {output_file} with shape: {result.shape}") 