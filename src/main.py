"""
Voice Agent - Main Entry Point
Orchestrates the voice interaction loop: Mic → ASR → NLU → Skills → TTS
"""

import asyncio
import signal
import sys
from pathlib import Path

from runtime.audio_in import AudioInput
from runtime.asr import SpeechRecognizer
from runtime.tts import TextToSpeech
from runtime.state import ConversationState
from runtime.barge_in import BargeInManager
from nlu.router import Router
from ui.console import Console


class VoiceAgent:
    def __init__(self):
        self.console = Console()
        self.audio_input = AudioInput()
        self.asr = SpeechRecognizer()
        self.tts = TextToSpeech()
        self.router = Router()
        self.state = ConversationState()
        self.barge_in = BargeInManager(self.audio_input, self.tts)
        self.running = False
        
    async def start(self):
        """Start the voice agent loop"""
        self.running = True
        self.console.show_status("Starting Voice Agent...")
        
        # Setup signal handlers for clean shutdown
        signal.signal(signal.SIGINT, lambda s, f: asyncio.create_task(self.stop()))
        
        self.console.show_status("Ready - Listening...")
        
        # Start audio input
        await self.audio_input.start()
        
        # Main loop
        while self.running:
            try:
                # Wait for voice activity
                audio_data = await self.audio_input.get_utterance()
                
                if audio_data is None:
                    continue
                
                # Process the utterance
                await self.process_utterance(audio_data)
                
            except Exception as e:
                self.console.show_error(f"Error: {e}")
                await asyncio.sleep(0.5)
    
    async def process_utterance(self, audio_data):
        """Process a single user utterance"""
        self.console.show_status("Transcribing...")
        
        # Speech to text
        text = await self.asr.transcribe(audio_data)
        
        if not text or len(text.strip()) < 2:
            self.console.show_status("Listening...")
            return
        
        # Show user's transcription
        print(f"\n🗣️  You: {text}")
        self.console.show_transcript(text, is_final=True)
        
        # Add to conversation history
        self.state.add_user_message(text)
        
        # Route to appropriate handler
        self.console.show_status("Thinking...")
        response = await self.router.route(text, self.state)
        
        if response:
            self.state.add_assistant_message(response)
            
            # Show AI's response
            print(f"🤖 AI: {response}\n")
            
            # Speak the response
            self.console.show_status("Speaking...")
            await self.tts.speak(response)
        
        self.console.show_status("Listening...")
    
    async def stop(self):
        """Clean shutdown"""
        self.console.show_status("Shutting down...")
        self.running = False
        await self.audio_input.stop()
        self.tts.stop()
        self.console.show_status("Goodbye!")
        sys.exit(0)


async def main():
    agent = VoiceAgent()
    await agent.start()


if __name__ == "__main__":
    asyncio.run(main())