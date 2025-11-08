"""
Barge-in Manager
Stops TTS when user starts speaking
"""

import asyncio


class BargeInManager:
    def __init__(self, audio_input, tts):
        """
        Initialize barge-in manager
        
        Args:
            audio_input: AudioInput instance
            tts: TextToSpeech instance
        """
        self.audio_input = audio_input
        self.tts = tts
        self.monitoring = False
        self.monitor_task = None
    
    async def start_monitoring(self):
        """Start monitoring for user speech during TTS"""
        if self.monitoring:
            return
        
        self.monitoring = True
        self.monitor_task = asyncio.create_task(self._monitor_loop())
    
    async def stop_monitoring(self):
        """Stop monitoring"""
        self.monitoring = False
        if self.monitor_task:
            self.monitor_task.cancel()
            try:
                await self.monitor_task
            except asyncio.CancelledError:
                pass
    
    async def _monitor_loop(self):
        """Monitor for user speech and interrupt TTS"""
        try:
            while self.monitoring:
                # Check if TTS is speaking
                if self.tts.is_speaking:
                    # Check if user started speaking
                    if self.audio_input.is_user_speaking():
                        print("\n[Barge-in detected - stopping TTS]")
                        self.tts.stop()
                        await asyncio.sleep(0.5)  # Brief pause before resuming
                
                await asyncio.sleep(0.1)  # Check every 100ms
                
        except asyncio.CancelledError:
            pass
        except Exception as e:
            print(f"Barge-in monitor error: {e}")