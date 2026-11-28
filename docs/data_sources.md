# Data Sources

## 1. PhysioNet Multi-camera Gait/Posture Dataset
- Link: https://physionet.org/content/multi-gait-posture/1.0.0/
- License: CC BY 4.0 (open access, citation required)
- Description: 14 healthy participants walking with a robotic walker. Contains depth frames and Xsens joint-angle data (approx. 166K frames, 92 minutes).
- Why we chose it: Public reference data for joint-angle measurements and for demonstrating our data cleaning pipeline.
- Limitations: Depth images only (no RGB), gait only (no rehab exercises), healthy subjects only. MediaPipe cannot run on it directly.
- - Downloaded: LICENSE.txt, processed_data_description.txt, raw_data_description.txt, subject_metadata.csv
- Location: data/raw/physionet_gait/