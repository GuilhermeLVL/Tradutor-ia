"""
Captura de áudio do microfone com VAD e resample para 16kHz mono PCM 16-bit.
"""
import sounddevice as sd
import numpy as np
import threading
import queue
import webrtcvad
import time

class MicCapture:
    def __init__(self, samplerate=16000, frame_duration_ms=30, device=None):
        self.samplerate = samplerate
        self.frame_duration_ms = frame_duration_ms
        self.device = device
        self.channels = 1
        self.q = queue.Queue()
        self.running = False
        self.vad = webrtcvad.Vad(2)  # 0-3: agressividade
        self.thread = None

    def _callback(self, indata, frames, time_info, status):
        if status:
            print(f"MicCapture status: {status}")
        audio = indata[:, 0].copy()
        self.q.put(audio)

    def start(self):
        self.running = True
        self.thread = threading.Thread(target=self._run)
        self.thread.start()

    def _run(self):
        with sd.InputStream(samplerate=self.samplerate, channels=self.channels, dtype='int16',
                            callback=self._callback, device=self.device):
            while self.running:
                try:
                    audio = self.q.get(timeout=0.1)
                    # VAD
                    is_speech = self.vad.is_speech(audio.tobytes(), self.samplerate)
                    ts = time.monotonic()
                    if is_speech:
                        print(f"[MIC] Speech detected at {ts:.2f}")
                except queue.Empty:
                    continue

    def stop(self):
        self.running = False
        if self.thread:
            self.thread.join()
