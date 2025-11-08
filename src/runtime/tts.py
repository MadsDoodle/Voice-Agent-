"""
Text-to-Speech (TTS)
Converts text to audio and plays it
"""

import asyncio
import pyttsx3
import os
from threading import Thread, Event


class TextToSpeech:
    def __init__(self):
        self.engine = pyttsx3.init()
        
        # Get available voices
        voices = self.engine.getProperty('voices')
        
        # Get preferred voice from environment or use defaults
        env_voice = os.getenv('TTS_VOICE', 'Samantha')
        preferred_voices = [env_voice, 'Samantha', 'Alex', 'Karen', 'Daniel', 'Fiona', 'Moira', 'Tessa']
        
        best_voice = None
        if voices:
            # Try to find a preferred high-quality voice
            for voice in voices:
                for preferred in preferred_voices:
                    if preferred.lower() in voice.name.lower():
                        best_voice = voice.id
                        print(f"🎙️  Using voice: {voice.name}")
                        break
                if best_voice:
                    break
            
            # If no preferred voice found, use the first one
            if not best_voice:
                best_voice = voices[0].id
                print(f"🎙️  Using voice: {voices[0].name}")
            
            self.engine.setProperty('voice', best_voice)
        
        # Get voice settings from environment or use defaults
        rate = int(os.getenv('TTS_RATE', '185'))
        volume = float(os.getenv('TTS_VOLUME', '1.0'))
        
        # Optimize voice settings for clarity
        self.engine.setProperty('rate', rate)
        self.engine.setProperty('volume', volume)
        
        self.is_speaking = False
        self.stop_flag = Event()
        
    async def speak(self, text):
        """
        Speak the given text
        
        Args:
            text: Text to speak
        """
        if not text:
            return
        
        self.is_speaking = True
        self.stop_flag.clear()
        
        # Run TTS in a separate thread
        loop = asyncio.get_event_loop()
        await loop.run_in_executor(None, self._speak_blocking, text)
        
        self.is_speaking = False
    
    def _speak_blocking(self, text):
        """Blocking speech method (run in thread)"""
        try:
            self.engine.say(text)
            self.engine.runAndWait()
        except Exception as e:
            print(f"TTS error: {e}")
    
    def stop(self):
        """Stop current speech"""
        if self.is_speaking:
            try:
                self.engine.stop()
                self.stop_flag.set()
            except:
                pass
        self.is_speaking = False
    
    def set_voice(self, voice_index=0):
        """
        Change voice
        
        Args:
            voice_index: Index of voice to use
        """
        voices = self.engine.getProperty('voices')
        if 0 <= voice_index < len(voices):
            self.engine.setProperty('voice', voices[voice_index].id)
    
    def set_rate(self, rate=175):
        """Set speech rate (words per minute)"""
        self.engine.setProperty('rate', rate)
    
    def set_volume(self, volume=0.9):
        """Set volume (0.0 to 1.0)"""
        self.engine.setProperty('volume', volume)
    
    def list_voices(self):
        """List available voices"""
        voices = self.engine.getProperty('voices')
        return [(i, v.name) for i, v in enumerate(voices)]