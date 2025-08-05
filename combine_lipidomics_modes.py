import pandas as pd

# the columns we want to keep
sample_cols = [
    'HL60_CBD2', 'HL60_CBD3', 'HL60_CBD4', 'HL60_CBD5',
    'HL60_CTR1', 'HL60_CTR2', 'HL60_CTR3', 'HL60_CTR5'
]
keep_cols = ['LIPID_ABBREVIATION'] + sample_cols

# positive mode data - get rid of HL60_CBD1 if it's there
pos = pd.read_csv('ST003196Positive_merged.csv')
if 'HL60_CBD1' in pos.columns:
    pos = pos.drop(columns=['HL60_CBD1'])
# make sure we have all the columns we want (fill with NaN if missing)
pos = pos.reindex(columns=keep_cols)

# negative mode data - get rid of HL60_CTR4 if it's there
neg = pd.read_csv('ST003196Negative_merged.csv')
if 'HL60_CTR4' in neg.columns:
    neg = neg.drop(columns=['HL60_CTR4'])
# make sure we have all the columns we want (fill with NaN if missing)
neg = neg.reindex(columns=keep_cols)

# combine the two datasets together
combined = pd.concat([pos, neg], axis=0, ignore_index=True)

# save the combined data
combined.to_csv('ST003196_combined_abbreviations_only.csv', index=False)
print('Saved ST003196_combined_abbreviations_only.csv with shape:', combined.shape) 