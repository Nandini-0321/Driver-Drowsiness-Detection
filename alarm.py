import pygame
import os
import threading
import time

class AlarmSystem:
    def __init__(self, alarm_path="static/alarm.wav"):
        self.alarm_path = alarm_path
        self.alarm_on = False
        self._stop_event = threading.Event()
        
        # Initialize pygame mixer
        pygame.mixer.init()
        if not os.path.exists(self.alarm_path):
            print(f"[ERROR] Alarm file {self.alarm_path} not found.")
            self.sound = None
        else:
            self.sound = pygame.mixer.Sound(self.alarm_path)

    def _play_loop(self):
        """Worker thread to keep playing the sound while alarm_on is True"""
        if not self.sound:
            return
            
        while self.alarm_on:
            # Play sound on an available channel
            channel = self.sound.play()
            # Wait for sound to finish or alarm to be turned off
            while channel.get_busy() and self.alarm_on:
                time.sleep(0.1)
        
        print("[INFO] Alarm thread stopped.")

    def start_alarm(self):
        """Starts the alarm sound in a separate thread if not already playing"""
        if not self.alarm_on:
            self.alarm_on = True
            print("[INFO] Starting alarm thread...")
            t = threading.Thread(target=self._play_loop)
            t.daemon = True
            t.start()

    def stop_alarm(self):
        """Stops the alarm instantly"""
        if self.alarm_on:
            self.alarm_on = False
            if self.sound:
                pygame.mixer.stop()
            print("[INFO] Alarm stopped.")
