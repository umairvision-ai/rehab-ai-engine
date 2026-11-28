import pandas as pd

RAW = "data/raw/physionet_gait/subject_metadata.csv"
OUT = "data/processed/subject_metadata_clean.csv"

df = pd.read_csv(RAW)
print("Rows before cleaning:", len(df))

# Step 1: consistent column names (also fixes the 'Lenght' typo)
df = df.rename(columns={
    "Participant ID": "participant_id",
    "Gender": "gender",
    "Age (years)": "age_years",
    "Body mass (kg)": "body_mass_kg",
    "Body height (m)": "body_height_m",
    "Hip height (m)": "hip_height_m",
    "Shoe Lenght": "shoe_length",
    "Shoulder Height": "shoulder_height",
    "Shoulder Width": "shoulder_width",
    "Elbow Span": "elbow_span",
    "Wrist Span": "wrist_span",
    "Arm Span": "arm_span",
    "Hip Width": "hip_width",
    "Knee Height": "knee_height",
    "Ankle Height": "ankle_height",
})

# Step 2: find implausible ankle heights (a normal ankle is ~0.08-0.12 m)
bad = df["ankle_height"] > 0.3
print("\nSuspicious rows:")
print(df.loc[bad, ["participant_id", "body_height_m", "ankle_height"]])

# Step 3: do not guess the true value; flag it and blank it out
df["ankle_height_flagged"] = bad
df.loc[bad, "ankle_height"] = float("nan")

# Step 4: save cleaned copy (raw file stays untouched)
df.to_csv(OUT, index=False)
print("\nRows after cleaning:", len(df))
print("Saved to:", OUT)
print(df["ankle_height"].describe())