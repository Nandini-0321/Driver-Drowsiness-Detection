import cv2
import dlib
import numpy as np
import threading
from imutils import face_utils
from playsound import playsound
import os
import time

from utils.ear import eye_aspect_ratio, mouth_aspect_ratio

class DrowsinessDetector:
    def __init__(self, predictor_path="shape_predictor_68_face_landmarks.dat", alarm_path="static/alarm.wav"):
        """
        Initialize the drowsiness detector with parameters and models.
        """
        # Thresholds
        self.EAR_THRESHOLD = 0.25      # Below this, eye is considered closed
        self.EAR_FRAMES = 20           # Number of consecutive frames eye must be closed to trigger alarm
        self.MAR_THRESHOLD = 0.70      # Above this, considered yawning
        
        # State tracking
        self.frame_counter = 0
        self.alarm_on = False
        self.status = "Active"         # Status text
        self.color = (0, 255, 0)       # Green for active

        self.alarm_path = alarm_path
        
        # Initialize dlib's face detector and landmark predictor
        print("[INFO] Loading facial landmark predictor...")
        self.detector = dlib.get_frontal_face_detector()
        if not os.path.exists(predictor_path):
            raise FileNotFoundError(f"Predictor model not found: {predictor_path}. Please download 'shape_predictor_68_face_landmarks.dat'.")
        self.predictor = dlib.shape_predictor(predictor_path)

        # Get the indices for the left and right eyes
        (self.lStart, self.lEnd) = face_utils.FACIAL_LANDMARKS_IDXS["left_eye"]
        (self.rStart, self.rEnd) = face_utils.FACIAL_LANDMARKS_IDXS["right_eye"]
        (self.mStart, self.mEnd) = face_utils.FACIAL_LANDMARKS_IDXS["inner_mouth"]

    def sound_alarm(self):
        """
        Plays the alarm sound in a separate thread.
        """
        if os.path.exists(self.alarm_path):
            try:
                playsound(self.alarm_path)
            except Exception as e:
                print(f"[ERROR] Could not play alarm: {e}")
                
        # We assume the sound finishes playing, but ideally, we should control it.
        # For simplicity, we flip the flag back so it can be re-triggered if still drowsy,
        # but to prevent immediate overlapping, we sleep for the duration (approx).
        time.sleep(1.0)
        self.alarm_on = False

    def process_frame(self, frame):
        """
        Process a single BGR frame, detect faces, landmarks, and calculate EAR/MAR.
        Returns the processed frame.
        """
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        
        # Detect faces
        faces = self.detector(gray, 0)

        self.status = "Active"
        self.color = (0, 255, 0) # Green
        ear = 0.0
        mar = 0.0

        for face in faces:
            # Get facial landmarks
            shape = self.predictor(gray, face)
            shape = face_utils.shape_to_np(shape)

            # Extract eyes and mouth coordinates
            leftEye = shape[self.lStart:self.lEnd]
            rightEye = shape[self.rStart:self.rEnd]
            innerMouth = shape[self.mStart:self.mEnd]

            # Calculate EAR and MAR
            leftEAR = eye_aspect_ratio(leftEye)
            rightEAR = eye_aspect_ratio(rightEye)
            ear = (leftEAR + rightEAR) / 2.0
            
            mar = mouth_aspect_ratio(innerMouth)

            # Draw eye contours
            leftEyeHull = cv2.convexHull(leftEye)
            rightEyeHull = cv2.convexHull(rightEye)
            cv2.drawContours(frame, [leftEyeHull], -1, (0, 255, 0), 1)
            cv2.drawContours(frame, [rightEyeHull], -1, (0, 255, 0), 1)
            
            # Draw mouth contour
            mouthHull = cv2.convexHull(innerMouth)
            cv2.drawContours(frame, [mouthHull], -1, (0, 255, 255), 1)

            # Yawn check (optional info display)
            if mar > self.MAR_THRESHOLD:
                cv2.putText(frame, "Yawning!", (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)

            # Drowsiness detection logic
            if ear < self.EAR_THRESHOLD:
                self.frame_counter += 1

                # If the eyes were closed for a sufficient number of frames
                if self.frame_counter >= self.EAR_FRAMES:
                    self.status = "DROWSY"
                    self.color = (0, 0, 255) # Red

                    if not self.alarm_on:
                        self.alarm_on = True
                        t = threading.Thread(target=self.sound_alarm)
                        t.daemon = True
                        t.start()
            else:
                self.frame_counter = 0

            # Only process the first detected face for simplicity and performance
            break

        # Display Information on frame
        cv2.putText(frame, f"EAR: {ear:.2f}", (300, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 0, 0), 2)
        cv2.putText(frame, f"MAR: {mar:.2f}", (300, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 0, 0), 2)
        
        cv2.putText(frame, f"STATUS: {self.status}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, self.color, 2)
        
        if self.status == "DROWSY":
             # Add alert border or larger text
             cv2.putText(frame, "WAKE UP!", (200, 200), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 0, 255), 3)

        return frame
