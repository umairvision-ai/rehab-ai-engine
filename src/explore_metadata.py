import pandas as pd

df = pd.read_csv("data/raw/physionet_gait/subject_metadata.csv")

print("Shape:", df.shape)
print(df.head())
print(df.dtypes)
print(df.isna().sum())
print(df.describe())