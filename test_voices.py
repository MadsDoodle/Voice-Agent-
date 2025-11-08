#!/usr/bin/env python3
"""
Test different TTS voices to find the best one
Run this to hear all available voices and choose your favorite
"""

import pyttsx3

def test_voices():
    engine = pyttsx3.init()
    voices = engine.getProperty('voices')
    
    print("\n" + "="*60)
    print("🎙️  Available Voices on Your System")
    print("="*60 + "\n")
    
    test_text = "Hello Ashirbani ! This is how I sound. Do you like my voice?"
    
    for i, voice in enumerate(voices):
        print(f"\n[{i}] {voice.name}")
        print(f"    ID: {voice.id}")
        print(f"    Languages: {voice.languages}")
        
        # Test the voice
        engine.setProperty('voice', voice.id)
        engine.setProperty('rate', 185)
        engine.setProperty('volume', 1.0)
        
        print(f"    🔊 Playing sample...")
        engine.say(test_text)
        engine.runAndWait()
        
        print(f"    ✓ Done")
    
    print("\n" + "="*60)
    print("To use a specific voice, update the preferred_voices list in:")
    print("src/runtime/tts.py")
    print("="*60 + "\n")

if __name__ == "__main__":
    test_voices()
