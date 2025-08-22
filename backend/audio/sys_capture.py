"""
Captura de áudio do sistema (loopback WASAPI) e resample para 16kHz mono PCM 16-bit.
"""
import soundcard as sc
import numpy as np
import threading
import queue
import time

class SystemCapture:
    def __init__(self, samplerate=16000, frame_duration_ms=30, device=None):
        self.samplerate = samplerate
        self.frame_duration_ms = frame_duration_ms
        self.device = device or sc.default_speaker()
        self.channels = 1
        self.q = queue.Queue()
        self.running = False
        self.thread = None

    def start(self):
        self.running = True
        self.thread = threading.Thread(target=self._run)
        self.thread.start()

    def _run(self):
        blocksize = int(self.samplerate * self.frame_duration_ms / 1000)
        with self.device.recorder(samplerate=self.samplerate, channels=self.channels) as rec:
            while self.running:
                data = rec.record(numframes=blocksize)
                ts = time.monotonic()
                self.q.put((data, ts))
                print(f"[SYS] Audio captured at {ts:.2f}")

    def stop(self):
        self.running = False
        if self.thread:
            self.thread.join()
