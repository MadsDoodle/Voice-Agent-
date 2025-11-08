"""
Conversation State Management
Keeps track of conversation history and last action
"""

from collections import deque
from datetime import datetime


class ConversationState:
    def __init__(self, max_history=10):
        """
        Initialize conversation state
        
        Args:
            max_history: Maximum number of turns to keep
        """
        self.max_history = max_history
        self.history = deque(maxlen=max_history)
        self.last_action = None
        self.user_name = None
        
    def add_user_message(self, text):
        """Add user message to history"""
        self.history.append({
            "role": "user",
            "content": text,
            "timestamp": datetime.now().isoformat()
        })
    
    def add_assistant_message(self, text):
        """Add assistant response to history"""
        self.history.append({
            "role": "assistant",
            "content": text,
            "timestamp": datetime.now().isoformat()
        })
    
    def set_last_action(self, action_type, target=None, details=None):
        """
        Record the last action taken
        
        Args:
            action_type: Type of action (e.g., "opened", "searched", "played")
            target: Target of action (e.g., "YouTube", "banana bread recipe")
            details: Additional details dict
        """
        self.last_action = {
            "type": action_type,
            "target": target,
            "details": details or {},
            "timestamp": datetime.now().isoformat()
        }
    
    def get_last_action(self):
        """Get the last action taken"""
        return self.last_action
    
    def get_recent_history(self, n=5):
        """
        Get recent conversation history
        
        Args:
            n: Number of recent turns to get
        
        Returns:
            List of recent messages
        """
        return list(self.history)[-n:]
    
    def get_context_for_llm(self, n=5):
        """
        Get conversation context formatted for LLM
        
        Args:
            n: Number of recent turns
        
        Returns:
            List of message dicts for LLM
        """
        recent = self.get_recent_history(n)
        return [{"role": msg["role"], "content": msg["content"]} for msg in recent]
    
    def clear_history(self):
        """Clear conversation history"""
        self.history.clear()
        self.last_action = None
    
    def get_last_user_message(self):
        """Get the most recent user message"""
        for msg in reversed(self.history):
            if msg["role"] == "user":
                return msg["content"]
        return None
    
    def can_repeat_action(self):
        """Check if there's an action that can be repeated"""
        return self.last_action is not None