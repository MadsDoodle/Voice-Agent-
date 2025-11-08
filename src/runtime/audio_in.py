"""
Audio Input with Voice Activity Detection
Captures mic audio and detects when user is speaking
"""

import asyncio
import numpy as np
import pyaudio
from collections import deque


class AudioInput:
    def __init__(self, rate=16000, chunk_size=1024):
        self.rate = rate
        self.chunk_size = chunk_size
        self.audio = pyaudio.PyAudio()
        self.stream = None
        self.running = False
        
        # VAD settings
        self.energy_threshold = 300  # Adjust based on your mic
        self.silence_duration = 1.5  # Seconds of silence to end utterance
        self.min_speech_duration = 0.3  # Min seconds to consider speech
        
        # State
        self.is_speaking = False
        self.speech_frames = []
        self.silence_frames = 0
        self.speech_frames_count = 0
        
    async def start(self):
        """Start capturing audio"""
        self.stream = self.audio.open(
            format=pyaudio.paInt16,
            channels=1,
            rate=self.rate,
            input=True,
            frames_per_buffer=self.chunk_size,
            stream_callback=None
        )
        self.running = True
        
    async def stop(self):
        """Stop capturing audio"""
        self.running = False
        if self.stream:
            self.stream.stop_stream()
            self.stream.close()
        self.audio.terminate()
    
    def calculate_energy(self, audio_chunk):
        """Calculate energy level of audio chunk"""
        audio_data = np.frombuffer(audio_chunk, dtype=np.int16)
        mean_squared = np.mean(audio_data.astype(np.float64)**2)
        return np.sqrt(max(0, mean_squared))  # Avoid negative values
    
    async def get_utterance(self):
        """
        Wait for and return a complete utterance
        Returns audio data when user finishes speaking
        """
        self.speech_frames = []
        self.is_speaking = False
        self.silence_frames = 0
        self.speech_frames_count = 0
        
        silence_threshold = int(self.silence_duration * self.rate / self.chunk_size)
        min_speech_frames = int(self.min_speech_duration * self.rate / self.chunk_size)
        
        while self.running:
            try:
                # Read audio chunk
                audio_chunk = self.stream.read(self.chunk_size, exception_on_overflow=False)
                energy = self.calculate_energy(audio_chunk)
                
                # Voice activity detection
                if energy > self.energy_threshold:
                    if not self.is_speaking:
                        self.is_speaking = True
                        print("🎤 Listening to you...", end="\r", flush=True)
                    
                    self.speech_frames.append(audio_chunk)
                    self.speech_frames_count += 1
                    self.silence_frames = 0
                    
                elif self.is_speaking:
                    # User might have stopped speaking
                    self.speech_frames.append(audio_chunk)
                    self.silence_frames += 1
                    
                    # End of utterance detected
                    if self.silence_frames >= silence_threshold:
                        if self.speech_frames_count >= min_speech_frames:
                            # Valid utterance
                            audio_data = b''.join(self.speech_frames)
                            return audio_data
                        else:
                            # Too short, reset
                            self.speech_frames = []
                            self.is_speaking = False
                            self.silence_frames = 0
                            self.speech_frames_count = 0
                
                await asyncio.sleep(0.01)
                
            except Exception as e:
                print(f"Audio capture error: {e}")
                await asyncio.sleep(0.1)
        
        return None
    
    def is_user_speaking(self):
        """Check if user is currently speaking (for barge-in)"""
        if not self.stream or not self.running:
            return False
        
        try:
            audio_chunk = self.stream.read(self.chunk_size, exception_on_overflow=False)
            energy = self.calculate_energy(audio_chunk)
            return energy > self.energy_threshold
        except:
            return False