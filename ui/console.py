"""
Console UI
Displays status, transcripts, and responses in the terminal
"""

from datetime import datetime
import sys


class Console:
    def __init__(self):
        self.status_colors = {
            "listening": "\033[92m",  # Green
            "processing": "\033[93m",  # Yellow
            "speaking": "\033[94m",    # Blue
            "error": "\033[91m",       # Red
            "reset": "\033[0m"         # Reset
        }
        
        print("\n" + "="*60)
        print("🎤 Voice Assistant Started")
        print("="*60 + "\n")
    
    def show_status(self, status: str):
        """
        Display current status
        
        Args:
            status: Status message
        """
        status_lower = status.lower()
        
        if "listening" in status_lower:
            color = self.status_colors["listening"]
            icon = "👂"
        elif "processing" in status_lower or "thinking" in status_lower:
            color = self.status_colors["processing"]
            icon = "🤔"
        elif "speaking" in status_lower:
            color = self.status_colors["speaking"]
            icon = "🔊"
        elif "error" in status_lower or "shutdown" in status_lower:
            color = self.status_colors["error"]
            icon = "⚠️"
        else:
            color = self.status_colors["reset"]
            icon = "ℹ️"
        
        reset = self.status_colors["reset"]
        timestamp = datetime.now().strftime("%H:%M:%S")
        
        # Clear line and show status
        sys.stdout.write(f"\r{color}{icon} [{timestamp}] {status}{reset}")
        sys.stdout.flush()
        
        if "shutdown" in status_lower or "goodbye" in status_lower:
            print()  # New line after final status
    
    def show_transcript(self, text: str, is_final: bool = True):
        """
        Display transcribed text
        
        Args:
            text: Transcribed text
            is_final: Whether this is the final transcript
        """
        if is_final:
            print(f"\n\n💬 You: {text}")
        else:
            # Partial transcript (live captioning)
            sys.stdout.write(f"\r💬 You: {text}...")
            sys.stdout.flush()
    
    def show_response(self, text: str):
        """
        Display assistant's response
        
        Args:
            text: Response text
        """
        print(f"🤖 Assistant: {text}\n")
    
    def show_error(self, error: str):
        """
        Display error message
        
        Args:
            error: Error message
        """
        color = self.status_colors["error"]
        reset = self.status_colors["reset"]
        print(f"\n{color}❌ Error: {error}{reset}\n")
    
    def show_action(self, action: str, target: str = ""):
        """
        Display action taken
        
        Args:
            action: Action type
            target: Action target
        """
        if target:
            print(f"⚡ Action: {action} → {target}")
        else:
            print(f"⚡ Action: {action}")
    
    def show_welcome(self):
        """Display welcome message"""
        print("\n" + "="*60)
        print("Welcome to Voice Assistant!")
        print("="*60)
        print("\nYou can:")
        print("  • Open websites: 'open Google'")
        print("  • Search the web: 'search for best laptops'")
        print("  • Get time/date: 'what time is it?'")
        print("  • Chat naturally about anything")
        print("  • Say 'help' for more commands")
        print("  • Say 'exit' or 'goodbye' to quit")
        print("\nPress Ctrl+C anytime to exit")
        print("="*60 + "\n")
    
    def clear_line(self):
        """Clear current line"""
        sys.stdout.write("\r" + " "*80 + "\r")
        sys.stdout.flush()