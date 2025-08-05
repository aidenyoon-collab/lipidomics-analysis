import pandas as pd

def merge_intensity_and_annotations(intensity_file, annotation_file, output_file):
    # read the intensity data
    df_intensity = pd.read_csv(intensity_file)
    # read the annotation data
    df_annot = pd.read_csv(annotation_file)

    # grab the sample columns (skip 'Samples' and 'group')
    sample_cols = [col for col in df_intensity.columns if col not in ['Samples', 'group']]

    # reshape the intensity matrix so mz_rt features become rows and samples become columns
    # first melt to long format
    df_intensity_long = df_intensity.melt(id_vars=['Samples', 'group'], value_vars=sample_cols,
                                          var_name='mz_rt', value_name='intensity')
    # then pivot to wide format
    df_intensity_wide = df_intensity_long.pivot_table(index='mz_rt', columns='Samples', values='intensity')

    # reset the index to get mz_rt as a regular column
    df_intensity_wide = df_intensity_wide.reset_index()

    # merge the annotation data with the intensity data
    df_merged = pd.merge(df_annot, df_intensity_wide, on='mz_rt', how='left')

    # save the merged file
    df_merged.to_csv(output_file, index=False)
    print(f"Saved merged file: {output_file}")

if __name__ == "__main__":
    merge_intensity_and_annotations(
        "ST003196Positive.csv",
        "ST003196Positive_annotations.csv",
        "ST003196Positive_merged.csv"
    )
    merge_intensity_and_annotations(
        "ST003196Negative.csv",
        "ST003196Negative_annotations.csv",
        "ST003196Negative_merged.csv"
    ) 