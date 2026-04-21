import bz2
import os
import wave
import struct
import math
import ssl

def download_and_extract_dlib_model():
    model_name = "shape_predictor_68_face_landmarks.dat"
    bz2_name = model_name + ".bz2"

    if not os.path.exists(model_name):
        if not os.path.exists(bz2_name):
             print(f"[ERROR] {bz2_name} not found. Please download it first.")
             return


        
        print(f"[INFO] Extracting {bz2_name}...")
        with bz2.BZ2File(bz2_name, 'rb') as file, open(model_name, 'wb') as out_file:
            out_file.write(file.read())
        
        os.remove(bz2_name)
        print("[INFO] Dlib model ready!")
    else:
        print("[INFO] Dlib model already exists.")

def generate_alarm_sound():
    os.makedirs('static', exist_ok=True)
    sound_path = os.path.join('static', 'alarm.wav')
    
    if not os.path.exists(sound_path):
        print("[INFO] Generating alarm sound...")
        # Generate a simple 1-second 880Hz beep for the alarm
        sample_rate = 44100
        duration = 1.0  # seconds
        frequency = 880.0  # Hz (A5)
        
        num_samples = int(sample_rate * duration)
        
        with wave.open(sound_path, 'w') as wav_file:
            wav_file.setnchannels(1)
            wav_file.setsampwidth(2)
            wav_file.setframerate(sample_rate)
            
            for i in range(num_samples):
                # Generates a square-like wave for a harsh alarm sound
                sample = int(32767.0 * math.sin(2.0 * math.pi * frequency * i / sample_rate))
                wav_file.writeframes(struct.pack('<h', sample))
        print("[INFO] Alarm sound ready!")
    else:
        print("[INFO] Alarm sound already exists.")

if __name__ == "__main__":
    download_and_extract_dlib_model()
    generate_alarm_sound()
    print("[SUCCESS] Setup complete. You can now run 'python app.py'")
