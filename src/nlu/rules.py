"""
Rule-based Intent Recognition
Simple pattern matching for common commands
"""

import re


class IntentRecognizer:
    def __init__(self):
        # Define intent patterns
        self.patterns = [
            # Browser open patterns
            {
                "intent": "open_site",
                "patterns": [
                    r"open\s+(google|youtube|gmail|facebook|twitter|reddit|github)",
                    r"go\s+to\s+(google|youtube|gmail|facebook|twitter|reddit|github)",
                    r"launch\s+(google|youtube|gmail|facebook|twitter|reddit|github)"
                ],
                "entity": "site"
            },
            
            # Web search patterns
            {
                "intent": "web_search",
                "patterns": [
                    r"search\s+(?:the\s+web\s+)?(?:for\s+)?(.+)",
                    r"look\s+up\s+(.+)",
                    r"find\s+(?:me\s+)?(?:information\s+(?:on|about)\s+)?(.+)",
                    r"google\s+(.+)"
                ],
                "entity": "query"
            },
            
            # Help patterns
            {
                "intent": "help",
                "patterns": [
                    r"help",
                    r"what\s+can\s+you\s+do",
                    r"what\s+are\s+your\s+commands",
                    r"show\s+(?:me\s+)?commands"
                ]
            },
            
            # Exit patterns
            {
                "intent": "exit",
                "patterns": [
                    r"(?:exit|quit|stop|goodbye|bye)",
                    r"shut\s+down",
                    r"turn\s+off"
                ]
            },
            
            # Repeat patterns
            {
                "intent": "repeat",
                "patterns": [
                    r"repeat\s+that",
                    r"say\s+that\s+again",
                    r"what\s+did\s+you\s+say",
                    r"do\s+that\s+again",
                    r"do\s+it\s+again"
                ]
            },
            
            # Time patterns
            {
                "intent": "get_time",
                "patterns": [
                    r"what\s+(?:time|is\s+it)",
                    r"tell\s+me\s+the\s+time",
                    r"current\s+time"
                ]
            },
            
            # Date patterns
            {
                "intent": "get_date",
                "patterns": [
                    r"what\s+(?:day|date)\s+is\s+it",
                    r"tell\s+me\s+the\s+date",
                    r"today'?s\s+date"
                ]
            },
            
            # Spotify patterns (for later)
            {
                "intent": "spotify_play",
                "patterns": [
                    r"play\s+(.+?)\s+(?:on\s+)?spotify",
                    r"spotify\s+play\s+(.+)"
                ],
                "entity": "track"
            },
            
            {
                "intent": "spotify_pause",
                "patterns": [
                    r"pause\s+(?:the\s+)?music",
                    r"stop\s+(?:the\s+)?music",
                    r"pause\s+spotify"
                ]
            }
        ]
    
    def recognize(self, text):
        """
        Recognize intent from text
        
        Args:
            text: User input text
        
        Returns:
            Dict with intent and entities, or None if no match
        """
        text = text.lower().strip()
        
        for intent_def in self.patterns:
            for pattern in intent_def["patterns"]:
                match = re.match(pattern, text, re.IGNORECASE)
                if match:
                    result = {"intent": intent_def["intent"]}
                    
                    # Extract entity if pattern has capture group
                    if match.groups() and "entity" in intent_def:
                        entity_value = match.group(1).strip()
                        result["entities"] = {intent_def["entity"]: entity_value}
                    
                    return result
        
        return None
    
    def get_help_text(self):
        """Return help text with available commands"""
        return """I can help you with:
• Open websites: "open Google", "open YouTube"
• Search the web: "search for best headphones"
• Get time/date: "what time is it?"
• Repeat actions: "do that again"
• General chat: just talk to me!
• Exit: "goodbye" or "exit"
"""