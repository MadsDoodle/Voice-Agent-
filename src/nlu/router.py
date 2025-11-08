"""
Intent Router
Decides whether to execute a skill or have a chat conversation
"""

import asyncio
from nlu.rules import IntentRecognizer
from skills.browser import BrowserSkill
from skills.search import SearchSkill
from skills.os_control import OSControlSkill
from chat.llm import ChatLLM


class Router:
    def __init__(self):
        self.intent_recognizer = IntentRecognizer()
        self.browser = BrowserSkill()
        self.search = SearchSkill()
        self.os_control = OSControlSkill()
        self.chat_llm = ChatLLM()
        
    async def route(self, text, state):
        """
        Route user input to appropriate handler
        
        Args:
            text: User input text
            state: ConversationState instance
        
        Returns:
            Response text to speak
        """
        # First try rule-based intent recognition
        intent_result = self.intent_recognizer.recognize(text)
        
        if intent_result:
            return await self._handle_intent(intent_result, text, state)
        else:
            # No rule matched - use chat LLM
            return await self._handle_chat(text, state)
    
    async def _handle_intent(self, intent_result, text, state):
        """Handle recognized intent"""
        intent = intent_result["intent"]
        entities = intent_result.get("entities", {})
        
        try:
            # Browser open
            if intent == "open_site":
                site = entities.get("site")
                result = await self.browser.open_site(site)
                state.set_last_action("opened", site)
                return result
            
            # Web search
            elif intent == "web_search":
                query = entities.get("query")
                result = await self.search.search_web(query)
                state.set_last_action("searched", query)
                return result
            
            # Help
            elif intent == "help":
                return self.intent_recognizer.get_help_text()
            
            # Exit
            elif intent == "exit":
                return "Goodbye!"
            
            # Repeat last action
            elif intent == "repeat":
                if state.can_repeat_action():
                    last_action = state.get_last_action()
                    return await self._repeat_action(last_action, state)
                else:
                    return "I don't have anything to repeat."
            
            # Time
            elif intent == "get_time":
                return self.os_control.get_current_time()
            
            # Date
            elif intent == "get_date":
                return self.os_control.get_current_date()
            
            # Spotify (placeholder for now)
            elif intent == "spotify_play":
                return "Spotify integration is not set up yet. You'll need to configure it first."
            
            elif intent == "spotify_pause":
                return "Spotify integration is not set up yet."
            
            else:
                return "I'm not sure how to handle that yet."
                
        except Exception as e:
            print(f"Error handling intent: {e}")
            return "Sorry, I ran into an issue with that."
    
    async def _handle_chat(self, text, state):
        """Handle general conversation"""
        try:
            response = await self.chat_llm.get_response(text, state)
            return response
        except Exception as e:
            print(f"Chat error: {e}")
            return "I'm having trouble thinking right now. Could you try again?"
    
    async def _repeat_action(self, last_action, state):
        """Repeat the last action"""
        action_type = last_action["type"]
        target = last_action["target"]
        
        if action_type == "opened":
            result = await self.browser.open_site(target)
            return f"Repeating: {result}"
        
        elif action_type == "searched":
            result = await self.search.search_web(target)
            return result
        
        else:
            return "I can't repeat that action."