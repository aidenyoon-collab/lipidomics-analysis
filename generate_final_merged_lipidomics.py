import pandas as pd

# map the lipid classes to broader categories for easier analysis
CATEGORY_MAP = {
    # phospholipids
    "Glycerophosphocholines [GP01]": "Phospholipid",
    "Glycerophosphoethanolamines [GP02]": "Phospholipid",
    "Glycerophosphoglycerols [GP03]": "Phospholipid",
    "Glycerophosphoinositols [GP06]": "Phospholipid",
    "Glycerophosphoserines [GP04]": "Phospholipid",
    "Glycerophosphates [GP10]": "Phospholipid",
    "Glycerophosphoglycerophosphoglycerols [GP12]": "Phospholipid",
    "Oxidized glycerophospholipids [GP20]": "Phospholipid",
    # sphingolipids
    "Sphingomyelins [SP03]": "Sphingolipid",
    "Ceramides [SP02]": "Sphingolipid",
    "Hexosylceramides [SP05]": "Sphingolipid",
    # neutral lipids
    "Triradylglycerols [GL03]": "Neutral lipid",
    "Diradylglycerols [GL02]": "Neutral lipid",
    "Cholesteryl esters [ST04]": "Neutral lipid",
    "Coenzyme Q [PR02]": "Neutral lipid",
    # free fatty acids
    "Fatty Acids and Conjugates [FA01]": "Free fatty acid",
    # acylcarnitines
    "Acylcarnitines [FA05]": "Acylcarnitine",
    # add more mappings as needed
}

# the sample columns we want to keep
SAMPLE_COLS = [
    "HL60_CBD2", "HL60_CBD3", "HL60_CBD4", "HL60_CBD5",
    "HL60_CTR1", "HL60_CTR2", "HL60_CTR3", "HL60_CTR5"
]

def map_category(main_class):
    return CATEGORY_MAP.get(main_class, "Other")

def process_file(filename, ion_mode):
    df = pd.read_csv(filename)
    # get rid of the sample columns we don't want
    drop_cols = [col for col in ["HL60_CBD1", "HL60_CTR4"] if col in df.columns]
    df = df.drop(columns=drop_cols)
    # add which ion mode this data came from
    df["Ion_Mode"] = ion_mode
    # add the broad lipid category
    df["Lipid_Category"] = df["LIPID_MAIN_CLASS"].map(map_category)
    # keep only the columns we need
    keep_cols = ["LIPID_ABBREVIATION", "LIPID_MAIN_CLASS", "Ion_Mode", "Lipid_Category"] + SAMPLE_COLS
    df = df[keep_cols]
    return df

if __name__ == "__main__":
    pos = process_file("ST003196Positive_merged.csv", "Positive")
    neg = process_file("ST003196Negative_merged.csv", "Negative")
    final = pd.concat([pos, neg], axis=0, ignore_index=True)
    final.to_csv("ST003196Final_Merged.csv", index=False)
    print("Saved ST003196Final_Merged.csv with shape:", final.shape) 