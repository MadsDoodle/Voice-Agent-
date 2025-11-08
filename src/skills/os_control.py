"""
OS Control Skill
Basic system controls (time, date, volume, etc.)
"""

import platform
import subprocess
from datetime import datetime


class OSControlSkill:
    def __init__(self):
        self.os_type = platform.system()  # 'Windows', 'Darwin' (macOS), 'Linux'
    
    def get_current_time(self):
        """Get current time"""
        now = datetime.now()
        time_str = now.strftime("%I:%M %p")
        return f"It's {time_str}."
    
    def get_current_date(self):
        """Get current date"""
        now = datetime.now()
        date_str = now.strftime("%A, %B %d, %Y")
        return f"Today is {date_str}."
    
    async def set_volume(self, level):
        """
        Set system volume
        
        Args:
            level: Volume level (0-100)
        
        Returns:
            Response text
        """
        try:
            if self.os_type == "Windows":
                # Windows volume control (requires nircmd or similar)
                return "Volume control on Windows requires additional setup."
            
            elif self.os_type == "Darwin":  # macOS
                # macOS volume (0-100)
                subprocess.run(["osascript", "-e", f"set volume output volume {level}"])
                return f"Volume set to {level} percent."
            
            elif self.os_type == "Linux":
                # Linux with ALSA
                subprocess.run(["amixer", "sset", "Master", f"{level}%"])
                return f"Volume set to {level} percent."
            
            else:
                return "Volume control not supported on this system."
                
        except Exception as e:
            print(f"Volume control error: {e}")
            return "I couldn't adjust the volume."
    
    async def open_application(self, app_name):
        """
        Open an application
        
        Args:
            app_name: Name of application
        
        Returns:
            Response text
        """
        app_name = app_name.lower()
        
        try:
            if self.os_type == "Windows":
                subprocess.Popen(app_name, shell=True)
                return f"Opening {app_name}."
            
            elif self.os_type == "Darwin":  # macOS
                subprocess.Popen(["open", "-a", app_name])
                return f"Opening {app_name}."
            
            elif self.os_type == "Linux":
                subprocess.Popen([app_name])
                return f"Opening {app_name}."
            
            else:
                return "Application launching not supported on this system."
                
        except Exception as e:
            print(f"App launch error: {e}")
            return f"I couldn't open {app_name}."
    
    def get_system_info(self):
        """Get basic system info"""
        system = platform.system()
        release = platform.release()
        return f"You're running {system} {release}."