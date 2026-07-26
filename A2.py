import pandas as pd
def label_encode(series):
    """
    Encodes a categorical column into integers.
    Returns:
        encoded_series
        mapping_dictionary
    """
    unique_values = sorted(series.dropna().unique())

    mapping = {}
    for i, value in enumerate(unique_values):
        mapping[value] = i

    encoded = series.map(mapping)

    return encoded, mapping


def one_hot_encode(series):
    """
    Converts a categorical column into one-hot encoded columns.
    Returns:
        DataFrame containing encoded columns
    """
    categories = sorted(series.dropna().unique())

    encoded_df = pd.DataFrame(index=series.index)

    for category in categories:
        column_name = f"{series.name}_{category}"
        encoded_df[column_name] = (series == category).astype(int)

    return encoded_df

file_path = ".\C:\Users\mchan\OneDrive\Documents\machine learning\lab3\Lab Session Data (1).xlsx"

df = pd.read_excel(file_path, sheet_name="marketing_campaign")

# Example: Label Encoding
education_encoded, education_mapping = label_encode(df["Education"])

print("Label Encoding Mapping:")
print(education_mapping)

print("\nEncoded Education Column:")
print(education_encoded.head())


# Example: One-Hot Encoding
marital_onehot = one_hot_encode(df["Marital_Status"])

print("\nOne-Hot Encoded Columns:")
print(marital_onehot.head())