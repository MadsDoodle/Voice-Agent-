"""
Automatic Speech Recognition (ASR)
Converts audio to text using Whisper
"""

import asyncio
import io
import numpy as np
import whisper
from pydub import AudioSegment


class SpeechRecognizer:
    def __init__(self, model_size="base"):
        """
        Initialize Whisper model
        Options: tiny, base, small, medium, large
        base is good balance of speed/accuracy
        """
        print(f"Loading Whisper {model_size} model...")
        self.model = whisper.load_model(model_size)
        print("Whisper model loaded")
        
    async def transcribe(self, audio_data, language="en"):
        """
        Transcribe audio data to text
        
        Args:
            audio_data: Raw audio bytes (16-bit PCM)
            language: Language code (default: en)
        
        Returns:
            Transcribed text string
        """
        try:
            # Convert raw bytes to numpy array
            audio_np = np.frombuffer(audio_data, dtype=np.int16).astype(np.float32) / 32768.0
            
            # Run transcription in thread pool (Whisper is CPU-bound)
            loop = asyncio.get_event_loop()
            result = await loop.run_in_executor(
                None,
                lambda: self.model.transcribe(
                    audio_np,
                    language=language,
                    fp16=False,
                    task="transcribe"
                )
            )
            
            text = result["text"].strip()
            return text
            
        except Exception as e:
            print(f"Transcription error: {e}")
            return ""
    
    async def transcribe_with_confidence(self, audio_data, language="en"):
        """
        Transcribe and return confidence score
        
        Returns:
            Tuple of (text, confidence)
        """
        try:
            audio_np = np.frombuffer(audio_data, dtype=np.int16).astype(np.float32) / 32768.0
            
            loop = asyncio.get_event_loop()
            result = await loop.run_in_executor(
                None,
                lambda: self.model.transcribe(
                    audio_np,
                    language=language,
                    fp16=False
                )
            )
            
            text = result["text"].strip()
            
            # Calculate average confidence from segments
            segments = result.get("segments", [])
            if segments:
                avg_confidence = sum(s.get("no_speech_prob", 0) for s in segments) / len(segments)
                confidence = 1.0 - avg_confidence
            else:
                confidence = 0.5
            
            return text, confidence
            
        except Exception as e:
            print(f"Transcription error: {e}")
            return "", 0.0