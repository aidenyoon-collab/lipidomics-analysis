import pandas as pd
import re

# map lipid abbreviations to their class and subclass
LIPID_MAP = {
    "TG": ("Glycerolipids [GL]", "Triacylglycerol"),
    "DG": ("Glycerolipids [GL]", "Diacylglycerol"),
    "MG": ("Glycerolipids [GL]", "Monoacylglycerol"),
    "PC": ("Glycerophospholipids [GP]", "Phosphatidylcholine"),
    "PE": ("Glycerophospholipids [GP]", "Phosphatidylethanolamine"),
    "PG": ("Glycerophospholipids [GP]", "Phosphatidylglycerol"),
    "PI": ("Glycerophospholipids [GP]", "Phosphatidylinositol"),
    "PS": ("Glycerophospholipids [GP]", "Phosphatidylserine"),
    "CL": ("Glycerophospholipids [GP]", "Cardiolipin"),
    "LPC": ("Glycerophospholipids [GP]", "Lysophosphatidylcholine"),
    "LPE": ("Glycerophospholipids [GP]", "Lysophosphatidylethanolamine"),
    "SM": ("Sphingolipids [SP]", "Sphingomyelin"),
    "Cer": ("Sphingolipids [SP]", "Ceramide"),
    "HexCer": ("Sphingolipids [SP]", "Hexosylceramide"),
    "ChE": ("Sterol lipids [ST]", "Cholesteryl ester"),
    "CoQ": ("Prenol lipids [PR]", "Coenzyme Q"),
    "FA": ("Fatty Acyls [FA]", "Fatty acid"),
    "AcCa": ("Fatty Acyls [FA]", "Acylcarnitine"),
    # we will add more as needed
}

# the sample columns we want to keep
SAMPLE_COLS = [
    "HL60_CBD2", "HL60_CBD3", "HL60_CBD4", "HL60_CBD5",
    "HL60_CTR1", "HL60_CTR2", "HL60_CTR3", "HL60_CTR5"
]

def infer_class_subclass(abbrev):
    """figure out what class and subclass a lipid belongs to based on its abbreviation"""
    match = re.match(r"([A-Za-z]+)", str(abbrev))
    if match:
        prefix = match.group(1)
        return LIPID_MAP.get(prefix, ("Unknown", "Unknown"))
    return ("Unknown", "Unknown")

def process_file(filename, ion_mode):
    """read a lipidomics file, figure out the classes, and add the ion mode info"""
    df = pd.read_csv(filename)
    # get rid of the sample columns we don't want
    drop_cols = [col for col in ["HL60_CBD1", "HL60_CTR4"] if col in df.columns]
    df = df.drop(columns=drop_cols)
    # add which ion mode this data came from
    df["ION_MODE"] = ion_mode
    # figure out the class and subclass for each lipid
    df[["LIPID_CLASS", "LIPID_SUBCLASS"]] = df["LIPID_ABBREVIATION"].apply(
        lambda x: pd.Series(infer_class_subclass(x))
    )
    # pick the columns we want and put them in order
    out_cols = (
        ["LIPID_ABBREVIATION", "ION_MODE", "LIPID_CLASS", "LIPID_SUBCLASS"] + SAMPLE_COLS
    )
    return df[out_cols]

if __name__ == "__main__":
    # process both positive and negative mode files
    pos = process_file("ST003196Positive_merged.csv", "Positive")
    neg = process_file("ST003196Negative_merged.csv", "Negative")
    # combine them together
    combined = pd.concat([pos, neg], axis=0, ignore_index=True)
    # save the results
    combined.to_csv("ST003196_Categorized.csv", index=False)
    print("Saved ST003196_Categorized.csv with shape:", combined.shape) 