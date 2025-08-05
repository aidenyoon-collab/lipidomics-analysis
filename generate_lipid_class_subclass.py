import pandas as pd
import re

# map lipid prefixes to their class and subclass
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
    # add more as needed
}

SAMPLE_COLS = [
    "HL60_CBD2", "HL60_CBD3", "HL60_CBD4", "HL60_CBD5",
    "HL60_CTR1", "HL60_CTR2", "HL60_CTR3", "HL60_CTR5"
]

def infer_class_subclass(abbrev):
    # grab the prefix (like TG, PC, SM, Cer, etc.)
    match = re.match(r"([A-Za-z]+)", str(abbrev))
    if match:
        prefix = match.group(1)
        return LIPID_MAP.get(prefix, ("Unknown", "Unknown"))
    return ("Unknown", "Unknown")

if __name__ == "__main__":
    df = pd.read_csv("ST003196Final_Merged.csv")
    # figure out the class and subclass for each lipid
    df[["LIPID_CLASS", "LIPID_SUBCLASS"]] = df["LIPID_ABBREVIATION"].apply(
        lambda x: pd.Series(infer_class_subclass(x))
    )
    # pick the columns we want
    out_cols = ["LIPID_ABBREVIATION", "LIPID_CLASS", "LIPID_SUBCLASS"] + SAMPLE_COLS
    df[out_cols].to_csv("ST003196Final_Merged_Class_Subclass.csv", index=False)
    print("Saved ST003196Final_Merged_Class_Subclass.csv with shape:", df[out_cols].shape) 