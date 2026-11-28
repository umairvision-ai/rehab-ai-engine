# Data Sources

## 1. PhysioNet Multi-camera Gait/Posture Dataset
- Link: https://physionet.org/content/multi-gait-posture/1.0.0/
- License: CC BY 4.0 (open access, citation required)
- Description: 14 healthy participants walking with a robotic walker. Contains depth frames and Xsens joint-angle data (approx. 166K frames, 92 minutes).
- Why we chose it: Public reference data for joint-angle measurements and for demonstrating our data cleaning pipeline.
- Limitations: Depth images only (no RGB), gait only (no rehab exercises), healthy subjects only. MediaPipe cannot run on it directly.
- Downloaded: LICENSE.txt, processed_data_description.txt, raw_data_description.txt, subject_metadata.csv
- Location: data/raw/physionet_gait/

### Cleaning log: subject_metadata.csv
- Before: 14 rows, 15 columns, no missing values.
- Problem 1: ankle_height had one value of 0.90 m (others 0.08-0.11 m). Physically impossible for a ~1.7 m person.
- Problem 2: column name typo ("Lenght") and inconsistent naming.
- Action: renamed columns to snake_case; flagged the outlier and set it to NaN instead of guessing the true value.
- After: 14 rows, 16 columns (added ankle_height_flagged).
- Why: the raw file is kept unchanged; cleaning is reproducible via src/clean_metadata.py.
- Verification: loaded means (age 25.4, mass 69.7, height 1.72 m) match the dataset paper.