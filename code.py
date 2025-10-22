import cv2
import numpy as np
import math

# Load the image
image = cv2.imread("sample.jpeg")
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Use the original ArUco dictionary
aruco_dict = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_ARUCO_ORIGINAL)
parameters = cv2.aruco.DetectorParameters()

# Detect markers
detector = cv2.aruco.ArucoDetector(aruco_dict, parameters)
corners, ids, _ = detector.detectMarkers(gray)

if ids is None:
    print("No ArUco markers detected.")
    exit()

# Find marker centers
centers = {}
for i, corner in enumerate(corners):
    c = corner[0]
    cx = int((c[0][0] + c[2][0]) / 2)
    cy = int((c[0][1] + c[2][1]) / 2)
    centers[int(ids[i][0])] = np.array([cx, cy], dtype=float)

# Sort markers by ID (0 -> 1 -> 2 ...)
sorted_ids = sorted(centers.keys())

# Helper function to compute turn (L/R)
def get_turn(v1, v2):
    # Normalize
    v1 = v1 / np.linalg.norm(v1)
    v2 = v2 / np.linalg.norm(v2)
    # Cross product z-component
    cross = v1[0]*v2[1] - v1[1]*v2[0]
    # Left or right turn
    return "L" if cross > 0 else "R"

# Generate path
turns = ["START"]
for i in range(1, len(sorted_ids) - 1):
    p0 = centers[sorted_ids[i - 1]]
    p1 = centers[sorted_ids[i]]
    p2 = centers[sorted_ids[i + 1]]
    v1 = p1 - p0
    v2 = p2 - p1
    turn = get_turn(v1, v2)
    turns.append(turn)
turns.append("END")

# Final string
path_string = " ".join(turns)
print(path_string)
