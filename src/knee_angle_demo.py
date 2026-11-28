import pandas as pd
from angles import calculate_angle

PATH = ("data/raw/physionet_gait/participant01/participant01_straight_0.3/"
        "participant01_straight_0.3_corridor1/normalized_skeleton_3d.csv")

df = pd.read_csv(PATH, index_col=0)
print("Frames:", len(df), "| Columns:", df.shape[1])
print("Missing values:", int(df.isna().sum().sum()))


def joint(name):
    return df[[f"{name}_x", f"{name}_y", f"{name}_z"]].to_numpy()


for side in ["right", "left"]:
    hip = joint(f"{side}_upper_leg")
    knee = joint(f"{side}_lower_leg")
    ankle = joint(f"{side}_foot")
    angle = calculate_angle(hip, knee, ankle)
    print(f"\n{side} knee angle (deg): "
          f"min={angle.min():.1f}, max={angle.max():.1f}, mean={angle.mean():.1f}")