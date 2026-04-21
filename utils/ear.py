"""
utils/ear.py
Enhanced EAR and MAR utilities.
"""

from scipy.spatial import distance as dist
import numpy as np

def eye_aspect_ratio(eye):
    # Vertical distances
    A = dist.euclidean(eye[1], eye[5])
    B = dist.euclidean(eye[2], eye[4])
    # Horizontal distance
    C = dist.euclidean(eye[0], eye[3])
    # EAR formula
    ear = (A + B) / (2.0 * C)
    return ear

def mouth_aspect_ratio(mouth):
    """
    Compute the Mouth Aspect Ratio (MAR).
    The inner mouth points (from dlib 68 points) are 60-67.
    Indices in the inner_mouth slice (8 points total) are:
    60:0, 61:1, 62:2, 63:3, 64:4, 65:5, 66:6, 67:7
    """
    # Vertical distances for inner mouth
    A = dist.euclidean(mouth[1], mouth[7])  # 61 and 67
    B = dist.euclidean(mouth[2], mouth[6])  # 62 and 66
    C = dist.euclidean(mouth[3], mouth[5])  # 63 and 65
    
    # Horizontal distance
    D = dist.euclidean(mouth[0], mouth[4])  # 60 and 64
    
    mar = (A + B + C) / (2.0 * D)
    return mar
