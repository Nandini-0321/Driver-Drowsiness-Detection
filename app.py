from flask import Flask, render_template, Response, jsonify, request
import cv2
import threading
import time
from detector import DrowsinessDetector

app = Flask(__name__)

# Global detector instance
detector = None

def init_detector():
    global detector
    if detector is None:
        try:
            detector = DrowsinessDetector()
        except Exception as e:
            print(f"[ERROR] Could not init detector: {e}")
            detector = None

class CameraStream:
    def __init__(self):
        self.camera = None
        self.streaming = False
        self._lock = threading.Lock()

    def start(self):
        with self._lock:
            if not self.streaming:
                self.camera = cv2.VideoCapture(0)
                # --- INCREASE HARDWARE RESOLUTION (HD) ---
                self.camera.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
                self.camera.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
                self.streaming = True
                print("[INFO] Camera started in HD mode...")

    def stop(self):
        with self._lock:
            if self.streaming:
                self.streaming = False
                if self.camera:
                    self.camera.release()
                self.camera = None
                print("[INFO] Camera stopped...")

cam = CameraStream()

def generate_frames():
    global detector
    init_detector()
    
    while cam.streaming:
        success, frame = cam.camera.read()
        if not success:
            break
            
        # --- IMAGE ENHANCEMENT PIPELINE ---
        import numpy as np
        
        # Step 1: Resize for performance balance
        frame = cv2.resize(frame, (640, 480))
        
        # Step 2: Brightness (+20) and Contrast (1.3x) Adjustment
        frame = cv2.convertScaleAbs(frame, alpha=1.3, beta=20)
        
        # Step 3: Noise Reduction (Bilateral Filter)
        frame = cv2.bilateralFilter(frame, 5, 65, 65)
        
        # Step 4: Histogram Equalization for Lighting
        lab = cv2.cvtColor(frame, cv2.COLOR_BGR2LAB)
        l_chan, a_chan, b_chan = cv2.split(lab)
        clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8,8))
        l_chan = clahe.apply(l_chan)
        lab = cv2.merge((l_chan, a_chan, b_chan))
        frame = cv2.cvtColor(lab, cv2.COLOR_LAB2BGR)
        
        # Step 5: Sharpness Enhancement
        kernel = np.array([[0, -1, 0], [-1, 5, -1], [0, -1, 0]])
        proc_frame = cv2.filter2D(frame, -1, kernel)
        
        if detector:
            proc_frame = detector.process_frame(proc_frame)
        
        # Encode to JPEG
        ret, buffer = cv2.imencode('.jpg', proc_frame)
        if not ret:
            continue
            
        frame_bytes = buffer.tobytes()
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')
    
    print("[INFO] Frame generation stopped.")

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/start_monitoring', methods=['POST'])
def start_monitoring():
    global detector
    init_detector()
    if detector:
        detector.is_monitoring = True
        cam.start()
        return jsonify({"status": "Started", "monitoring": True})
    return jsonify({"status": "Error", "message": "Detector not initialized"}), 500

@app.route('/stop_monitoring', methods=['POST'])
def stop_monitoring():
    global detector
    if detector:
        detector.is_monitoring = False
        detector.alarm.stop_alarm()
        detector.eye_closed_start_time = None
        detector.duration = 0.0
    cam.stop()
    return jsonify({"status": "Stopped", "monitoring": False})

@app.route('/video_feed')
def video_feed():
    if not cam.streaming:
        # Return empty image if not started
        return Response("Not currently streaming", mimetype='text/plain')
    return Response(generate_frames(), mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route('/status')
def status_api():
    if detector:
        return jsonify({
            "status": detector.status,
            "eye_status": detector.eye_status,
            "duration": round(detector.duration, 1),
            "ear": round(detector.current_ear, 2),
            "monitoring": detector.is_monitoring
        })
    return jsonify({"status": "Offline", "monitoring": False})

if __name__ == "__main__":
    # Ensure predictor file exists before launching
    import os
    if not os.path.exists("shape_predictor_68_face_landmarks.dat"):
        print("[CRITICAL] Model file not found. Run setup_project.py first.")
    else:
        app.run(debug=True, threaded=True, port=5000)
