import numpy as np


def calculate_angle(a, b, c):
    """Angle in degrees at point b, formed by a-b-c.
    Inputs: arrays of shape (3,) or (N, 3)."""
    a, b, c = np.asarray(a, float), np.asarray(b, float), np.asarray(c, float)
    ba = a - b
    bc = c - b
    dot = np.sum(ba * bc, axis=-1)
    norms = np.linalg.norm(ba, axis=-1) * np.linalg.norm(bc, axis=-1)
    cos_angle = np.clip(dot / norms, -1.0, 1.0)
    return np.degrees(np.arccos(cos_angle))


if __name__ == "__main__":
    # Self-test with known answers
    print(calculate_angle([1, 0, 0], [0, 0, 0], [0, 1, 0]))   # expect 90
    print(calculate_angle([1, 0, 0], [0, 0, 0], [-1, 0, 0]))  # expect 180
    print(calculate_angle([1, 0, 0], [0, 0, 0], [1, 1, 0]))   # expect 45