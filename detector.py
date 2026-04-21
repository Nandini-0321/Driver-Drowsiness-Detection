import cv2
import dlib
import time
import os
from imutils import face_utils
from utils.ear import eye_aspect_ratio, mouth_aspect_ratio
from alarm import AlarmSystem

class DrowsinessDetector:
    def __init__(self, predictor_path="shape_predictor_68_face_landmarks.dat", alarm_path="static/alarm.wav"):
        """
        Initialize the drowsiness detector with advanced time-based tracking.
        """
        # --- THRESHOLDS ---
        self.EAR_THRESHOLD = 0.25      # Below = closed eye
        self.TIME_THRESHOLD = 5.0      # Seconds before triggering alert (Strict 5s Rule)
        self.MAR_THRESHOLD = 0.7       # Yawn threshold
        
        # --- STATE TRACKING ---
        self.eye_closed_start_time = None
        self.is_monitoring = False
        self.status = "Monitoring..."
        self.eye_status = "Open"
        self.color = (0, 255, 0)
        self.current_ear = 0.0
        self.current_mar = 0.0
        self.duration = 0.0

        # --- ALARM SYSTEM ---
        self.alarm = AlarmSystem(alarm_path)
        
        # --- DLIB FACE/LANDMARK MODES ---
        print("[INFO] Initializing Dlib detectors...")
        self.detector = dlib.get_frontal_face_detector()
        if not os.path.exists(predictor_path):
             raise FileNotFoundError(f"Dlib model not found: {predictor_path}")
        self.predictor = dlib.shape_predictor(predictor_path)

        # Indices for eyes and inner mouth (points 60-67)
        (self.lStart, self.lEnd) = face_utils.FACIAL_LANDMARKS_IDXS["left_eye"]
        (self.rStart, self.rEnd) = face_utils.FACIAL_LANDMARKS_IDXS["right_eye"]
        (self.mStart, self.mEnd) = face_utils.FACIAL_LANDMARKS_IDXS["inner_mouth"]

    def process_frame(self, frame):
        """
        Core detection loop using strict 5-second timer logic.
        """
        if not self.is_monitoring:
            return frame

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        # Performance: resize might already be handled in app.py or here
        small_gray = cv2.resize(gray, (0, 0), fx=0.5, fy=0.5)
        
        # Detect faces on smaller frame for speed
        faces = self.detector(small_gray, 0)

        # Reset states for current frame
        found_face = False
        self.eye_status = "N/A"
        self.status = "Active"
        self.color = (0, 255, 0) # Default Green

        for face in faces:
            # Upscale coordinates back to original frame size
            new_face = dlib.rectangle(
                int(face.left() * 2), int(face.top() * 2),
                int(face.right() * 2), int(face.bottom() * 2)
            )
            
            shape = self.predictor(gray, new_face)
            shape = face_utils.shape_to_np(shape)

            leftEye = shape[self.lStart:self.lEnd]
            rightEye = shape[self.rStart:self.rEnd]
            innerMouth = shape[self.mStart:self.mEnd]

            leftEAR = eye_aspect_ratio(leftEye)
            rightEAR = eye_aspect_ratio(rightEye)
            self.current_ear = (leftEAR + rightEAR) / 2.0
            self.current_mar = mouth_aspect_ratio(innerMouth)
            
            found_face = True

            # --- STRICT LOGIC: TIME-BASED DETECTION (FIXED) ---
            if self.current_ear < self.EAR_THRESHOLD:
                self.eye_status = "Closed"
                if self.eye_closed_start_time is None:
                    # Just started closing
                    self.eye_closed_start_time = time.time()
                
                self.duration = time.time() - self.eye_closed_start_time
                
                # Check 5 second rule
                if self.duration >= self.TIME_THRESHOLD:
                    self.status = "DROWSY!"
                    self.color = (0, 0, 255) # Red
                    self.alarm.start_alarm()
            else:
                # Eyes are open
                self.eye_status = "Open"
                self.eye_closed_start_time = None
                self.duration = 0.0
                self.alarm.stop_alarm()

            # --- VISUAL FEEDBACK (OVERLAYS) ---
            # Eye outlines
            cv2.drawContours(frame, [cv2.convexHull(leftEye)], -1, self.color, 1)
            cv2.drawContours(frame, [cv2.convexHull(rightEye)], -1, self.color, 1)
            
            # Text on frame
            cv2.putText(frame, f"STATUS: {self.status}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, self.color, 2)
            cv2.putText(frame, f"EYES: {self.eye_status}", (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.7, self.color, 2)
            cv2.putText(frame, f"TIMER: {self.duration:.1f}s", (10, 90), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 0), 2)
            cv2.putText(frame, f"EAR: {self.current_ear:.2f}", (450, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
            
            if self.current_mar > self.MAR_THRESHOLD:
                cv2.putText(frame, "YAWNING DETECTED!", (150, 450), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 165, 255), 2)

            break # Only process one face for performance/production stability

        if not found_face:
            self.status = "NO FACE DETECTED"
            self.color = (0, 165, 255) # Orange
            self.duration = 0.0
            self.eye_closed_start_time = None
            self.alarm.stop_alarm()
            cv2.putText(frame, "SEARCHING FOR FACE...", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, self.color, 2)

        return frame
